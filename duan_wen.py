import re
import io
import random
import json
import time
from client import AzureClient,QwenClient
from pydub import AudioSegment
import azure.cognitiveservices.speech as speechsdk

class DuanWen:
    def __init__(
            self, 
            text: str, 
            text_name: str, 
            save_location: str, 
            has_title: bool,
            reject_pile: list[str], 
            options: list[str]
        ):
        self.__text: str = text
        self.__text_name: str = text_name
        self.__save_location: str = save_location
        self.__has_title: bool = has_title
        self.__client: AzureClient = AzureClient().get_client()
        self.__reject_pile: list[str] = reject_pile
        self.__options: list[str] = options
        self.__voice_list: list[str] = self.__get_voice_list()
        self.__SYSTEM_PROMPT: str = """
            你是一个中文教材文本结构分析助手。

            你的任务是识别输入文本的标题和正文。

            【分析规则】

            1. 根据上下文判断哪个部分是文章标题。
            2. 不要假设第一行一定是标题。
            3. 区分课文标题、章节编号、副标题和正文。
            4. 保留所有原始中文内容。
            5. 不要翻译、总结或修改原文。
            6. 如果无法确定标题，将 title 设置为空字符串。
            7. 正文必须保留标题以外的全部原文内容和顺序。
            8. 保留原文的段落结构和换行。

            【输出格式】

            只返回一个有效的 JSON 对象。

            JSON 必须且只能包含以下两个属性：

            1. "title"：字符串，无法确定标题时返回空字符串。
            2. "body"：字符串，包含标题以外的全部正文内容。

            禁止添加 subtitle、confidence、reasoning 或其他属性。
            禁止在 JSON 前后添加任何文字或 Markdown 代码块。

            【输出示例】

            {
                "title": "第一次见面",
                "body": "今天是星期一，天气很好。\\n\\n王明：你好！你叫什么名字？"
            }
        """
        self.__USER_PROMPT: str = self.__get_user_prompt()

    def __get_user_prompt(self) -> str:
        user_prompt: str = f"""
            请分析以下中文段文，识别标题并分离正文。

            【原文】

            {self.__text}
        """
        return user_prompt
    
    def __get_synthesizer(self) -> speechsdk.SpeechSynthesizer:
        return speechsdk.SpeechSynthesizer(
            speech_config=self.__client,
            audio_config=None,
        )

    def __get_voice_list(self) -> list[str]:
        voices: list[speechsdk.VoiceInfo] = self.__get_synthesizer().get_voices_async().get()
        voice_list: list[dict[str,str]] = []
        for voice in voices.voices:
            if str(voice.locale) in self.__options and str(voice.name) not in self.__reject_pile:
                voice_list.append(str(voice.name))
        return voice_list

    def __get_voice_index(self) -> int:
        return random.randrange(len(self.__voice_list))  

    def __extract_title_and_body(self) -> tuple[str, str]:
        if not self.__text.strip():
            raise ValueError("Input cannot be empty.")
        response: str = QwenClient().send_chat_request(
            system_prompt=self.__SYSTEM_PROMPT,
            user_prompt=self.__USER_PROMPT,
        )
        response = re.sub(
            r"<think>.*?</think>",
            "",
            response,
            flags=re.DOTALL,
        ).strip()
        json_start: int = response.find("{")
        json_end: int = response.rfind("}")
        if json_start == -1 or json_end == -1:
            raise ValueError(f"Qwen did not return valid JSON: {response}")
        json_response: str = response[json_start:json_end + 1]
        parsed: dict = json.loads(json_response)
        title: str = parsed["title"]
        body: str = parsed["body"]
        if not isinstance(title, str) or not isinstance(body, str):
            raise ValueError("response is not a string.")
        return title, body
    
    def __get_combined(self, voice: str, title: str, body: str) -> None:
        max_attempts: int = 3
        synthesis_successful: bool = False
        for attempt in range(1, max_attempts+1):
            try:
                self.__client.set_speech_synthesis_output_format(
                    speechsdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3
                )
                synthesizer = speechsdk.SpeechSynthesizer(
                    speech_config=self.__client,
                    audio_config=None
                )
                
                self.__client.speech_synthesis_voice_name = voice
                result_1 = synthesizer.speak_text_async(title).get()
                result_2 = synthesizer.speak_text_async(body).get()

                if result_1.reason == speechsdk.ResultReason.Canceled:
                    details = result_1.cancellation_details

                    print("Cancellation reason:", details.reason)
                    print("Cancellation error code:", details.error_code)
                    print("Cancellation details:", details.error_details)

                    raise RuntimeError("Azure title synthesis failed.")
                synthesis_successful = True
                break
            except Exception as e:
                error_message = str(e)
                print(f"Azure synthesis attempt {attempt} raised: {e}")

            if attempt < max_attempts:
                time.sleep(attempt * 2)
        if not synthesis_successful:
            raise RuntimeError(
                f"Azure synthesis failed after {max_attempts} attempts: {error_message}"
            )
        audio_1 = AudioSegment.from_file(
            io.BytesIO(result_1.audio_data),
            format="mp3"
        )
        audio_2 = AudioSegment.from_file(
            io.BytesIO(result_2.audio_data),
            format="mp3"            
        )
        combined = audio_1 + AudioSegment.silent(duration=500) + audio_2
        combined.export(f"{self.__save_location}/{self.__text_name}.mp3", format="mp3")

    def produce_duan_wen_narration(self) -> None:
        voice: str = self.__voice_list[self.__get_voice_index()]
        if not self.__has_title:
            max_attempts: int = 3
            synthesis_successful: bool = False
            for attempt in range(1, max_attempts+1):
                try:                   
                    self.__client.speech_synthesis_voice_name = voice
                    audio_config: speechsdk.audio.AudioOutputConfig = speechsdk.audio.AudioOutputConfig(
                        filename=f"{self.__save_location}/{self.__text_name}.mp3"
                    )
                    synthesizer: speechsdk.SpeechSynthesizer = speechsdk.SpeechSynthesizer(
                        speech_config=self.__client,
                        audio_config=audio_config
                    )
                    result: speechsdk.SpeechSynthesisResult = synthesizer.speak_text_async(self.__text).get()

                    if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
                        print(f"{self.__text_name}'s sample saved successfully.")
                    elif result.reason == speechsdk.ResultReason.Canceled:
                        print("Cancellation details:", result.cancellation_details.error_details)
                    else:
                        print(f"Result: {str(result.reason)}")
                    synthesis_successful = True
                    break
                except Exception as e:
                    error_message = str(e)
                    print(f"Azure synthesis attempt {attempt} raised: {e}")

                if attempt < max_attempts:
                    time.sleep(attempt * 2)
            if not synthesis_successful:
                raise RuntimeError(
                    f"Azure synthesis failed after {max_attempts} attempts: {error_message}"
                )
        else:
            title, body = self.__extract_title_and_body()
            self.__get_combined(voice, title, body)