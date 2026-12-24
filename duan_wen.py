import ollama
import io
import random
import json
from client import AzureClient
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
        self.__voice_list: list[dict[str,str]] = self.__get_voice_list()
        self.__PARSING_MODEL: str = "qwen3:1.7b"
        self.__SYSTEM_PROMPT: str = """
            你是一个中文教材文本结构分析助手。

            你的任务是识别输入文本的标题和正文。

            规则：
            1. 根据上下文判断哪个部分是文章标题。
            2. 不要假设第一行一定是标题。
            3. 区分课文标题、章节编号、副标题和正文。
            4. 保留所有原始中文内容。
            5. 不要翻译、总结或修改原文。
            6. 如果无法确定标题，返回 null。
            7. 正文必须保留原文的完整内容和顺序。

            请只返回 JSON，格式如下：

            {
                "title": "文章标题",
                "subtitle": null,
                "body": "文章正文",
                "confidence": 0.0
            }
        """

    def __get_synthesizer(self) -> speechsdk.SpeechSynthesizer:
        return speechsdk.SpeechSynthesizer(
            speech_config=self.__client,
            audio_config=None,
        )

    def __get_voice_list(self) -> list[dict[str,str]]:
        voices: list[speechsdk.VoiceInfo] = self.__get_synthesizer().get_voices_async().get()
        voice_list: list[dict[str,str]] = []
        for voice in voices.voices:
            if str(voice.locale) in self.__options and str(voice.name) not in self.__reject_pile:
                voice_list.append({str(voice.name): str(voice.locale)})
        return voice_list

    def __get_voice_index(self) -> int:
        return random.randrange(len(self.__voice_list))  

    def __extract_title(self) -> str:
        messages: list[dict[str, str]] = [
            {"role": "system", "content": self.__SYSTEM_PROMPT},
            {"role": "user", "content": self.__text}
        ]
        response = ollama.chat(
            model=self.__PARSING_MODEL,
            messages=messages,
            options={
                "temperature": 0
            }
        )
        return response.message.content
    
    def __get_title_and_body(self) -> tuple[str, str]:
        response: str = self.__extract_title()
        result: dict = json.loads(response)
        return result["title"], result["body"]
    
    def __get_combined(self, voice: str, locale: str, title: str, body: str) -> None:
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
        audio_1 = AudioSegment.from_file(
            io.BytesIO(result_1.audio_data),
            format="mp3"
        )
        audio_2 = AudioSegment.from_file(
            io.BytesIO(result_2.audio_data),
            format="mp3"            
        )
        combined = audio_1 + AudioSegment.silent(duration=1500) + audio_2
        combined.export(f"{self.__save_location}/{self.__text_name}.mp3", format="mp3")

    def produce_duan_wen_narration(self) -> None:
        voice_dict: dict[str, str] = self.__voice_list[self.__get_voice_index()]
        voice: str = next(iter(voice_dict))
        locale: str = voice_dict[voice]
        if not self.__has_title:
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
        else:
            title, body = self.__get_title_and_body()
            self.__get_combined(voice, locale, title, body)