import re
import io
import random
import json
import time
from client import AzureClient, QwenClient
from pydub import AudioSegment
import azure.cognitiveservices.speech as speechsdk

class DuiHua:
    def __init__(
            self, 
            text: str, 
            text_name: str, 
            save_location: str,  
            has_narration: bool,
            reject_pile: list[str], 
            options: list[str], 
            character_info: dict[str, str]):
        self.__text: str = text
        self.__text_name: str = text_name
        self.__save_location: str = save_location
        self.__has_narration: bool = has_narration
        self.__reject_pile: list[str] = reject_pile
        self.__options: list[str] = options
        self.__character_info: dict[str, str] = character_info
        self.__client: AzureClient = AzureClient().get_client()
        self.__SYSTEM_PROMPT: str = """
            你是一名中文教材对话文本分析助手。

            你的任务是分析从中文教材或故事中提取的 OCR 文本，
            并按照原文顺序，将所有需要朗读的内容整理成结构化数据。

            你必须只返回有效的 JSON，不得添加解释、注释、
            Markdown 标记或 JSON 以外的任何内容。

            【输出格式】

            返回一个 JSON 对象，包含一个名为 "dialogue" 的属性。

            "dialogue" 的值必须是一个列表。
            列表中的每个元素必须是一个字典，并且每个字典只能包含一个键值对。

            字典的键是需要朗读的中文文本。
            字典的值是朗读该文本的人物名称。

            【分类规则】

            0. 旁白的可选性
            - 并非所有文本都包含旁白。
            - 如果原文只有人物对话，则只输出人物对话。
            - 不得为了满足输出格式而自行生成旁白。
            - 不得将人物对话改判为旁白，以确保输出中包含旁白。
            - 只有原文中实际存在的标题、叙述性文字或其他需要朗读的旁白内容，才能标记为 "旁白"。

            1. 标题
            - 必须包含教材文章或对话的标题。
            - 标题属于旁白。
            - 说话人统一标记为 "旁白"。

            2. 旁白
            - 描述事件、环境、人物或背景的普通段落属于旁白。
            - 旁白的说话人统一标记为 "旁白"。
            - 特别标注的叙述性文字也必须包含。
            - 旁白可能出现在人物对话之间。
            - 必须按照原文顺序保留旁白的位置。

            3. 人物对话
            - 识别每个人物实际说出的内容。
            - 将对话分配给对应的人物。
            - 删除对话开头的人物姓名及其后面的冒号（包括中文冒号和英文冒号）。
            - 不得将人物姓名或冒号保留在字典的键中。

            4. 对话中的非口语说明
            - 某些对话行中可能包含动作、表情、语气或其他情境说明。
            - 例如：（笑着）、（看着王明）等。
            - 这些说明不是人物实际说出的内容，应当从对话中删除。
            - 不要将这些说明单独转换成旁白。
            - 只保留人物实际说出的内容。
            - 如果括号中的内容可能是实际说出的文字，而不是动作或情境说明，则不要擅自删除。

            5. 多人同时发言
            - 如果两个人或更多人物同时说出相同的话，必须为每个人物分别创建一个字典。
            - 例如：
            王先生，王小姐：对！就是这样！
            - 应当生成：
            {"对！就是这样！": "王先生"}
            {"对！就是这样！": "王小姐"}
            - 每个人物的发言内容必须完全相同。
            - 按照原文中人物姓名出现的顺序排列。

            6. 重复文本
            - 每个字典的键必须唯一。
            - 如果相同的发言内容重复出现，应在后续重复文本的末尾添加一个或多个普通空格。
            - 不得修改实际朗读的文字。
            - 不得删除或合并重复的发言。

            7. 顺序
            - 必须严格按照原文的阅读顺序排列所有内容。
            - 不得按照人物姓名分组。
            - 不得将旁白和人物对话分开排列。
            - 不得改变任何内容的原始顺序。
            - 每一段需要朗读的内容都必须保留。

            8. 文本完整性
            - 保留原文的中文措辞和标点符号。
            - 不得翻译、改写、概括或润色。
            - 不得自行补充原文中不存在的对话。
            - 不得擅自纠正 OCR 错误。
            - 不得遗漏实际需要朗读的内容。

            9. 不确定的情况
            - 如果无法确定某段文字属于哪个人物，不得擅自编造人物姓名。
            - 如果可以确定某段文字属于旁白，则将说话人标记为 "旁白"。
            - 如果无法确定某段文字是否属于旁白或人物对话，应采取最保守的判断。
            - 如果无法确定某段文字是否属于旁白，不得仅仅因为缺少旁白而将其标记为旁白。

            【输出示例】

            {
            "dialogue": [
                {"第一课：初次见面": "旁白"},
                {"今天是星期一，天气很好。": "旁白"},
                {"你好！你叫什么名字？": "王明"},
                {"你好！我叫李华。": "李华"},
                {"很高兴认识你！": "王明"},
                {"很高兴认识你！ ": "李华"},
                {"他们一起走进教室。": "旁白"}
            ]
            }

            再次强调：
            - 每段内容必须使用一个独立的字典。
            - 每个字典只能包含一个键值对。
            - 键只能包含实际需要朗读的文字。
            - 值必须是说话人的姓名。
            - 所有旁白的说话人必须统一为 "旁白"。
            - 必须保留原文顺序。
            - 只返回 JSON。
        """

    def __get_synthesizer(self) -> speechsdk.SpeechSynthesizer:
        return speechsdk.SpeechSynthesizer(
            speech_config=self.__client,
            audio_config=None,
        )  
          
    def __get_voice_list(self) -> tuple[list[str],list[str]]:
        voices: list[speechsdk.VoiceInfo] = self.__get_synthesizer().get_voices_async().get()
        female_voices = []
        male_voices = []
        for voice in voices.voices:
            if str(voice.locale) in self.__options and str(voice.name) not in self.__reject_pile:
                if str(voice.gender) == "SynthesisVoiceGender.Female":
                    female_voices.append(str(voice.name))
                else:
                    male_voices.append(str(voice.name))
        return female_voices, male_voices

    def __get_male_female_char_list(self) -> tuple[list[str], list[str]]:
        women: list[str] = []
        men: list[str] = []
        for key, value in self.__character_info.items():
            if self.__character_info[key] == "Female":
                women.append(key)
            else:
                men.append(key)
        return women, men

    def __get_character_voice_map(self) -> dict[str, str]:
        women, men = self.__get_male_female_char_list()
        female_voices, male_voices = self.__get_voice_list()
        selected_females: list[int] = random.sample(range(len(female_voices)), len(women))
        selected_males: list[int] = random.sample(range(len(male_voices)), len(men))
        character_voice_map: dict[str, str] = {}
        for woman, selected_female in zip(women, selected_females):
            character_voice_map[woman] = female_voices[selected_female]
        for man, selected_male in zip(men, selected_males):
            character_voice_map[man] = male_voices[selected_male]
        if self.__has_narration:
            combined_voices = female_voices + male_voices
            for key in character_voice_map:
                if character_voice_map[key] in combined_voices:
                    combined_voices.remove(character_voice_map[key])
            narrator_pos: int = random.randrange(len(combined_voices))
            character_voice_map["旁白"] = combined_voices[narrator_pos]
        return character_voice_map

    def __build_user_prompt(self) -> str:
        return f"""
            Parse the following Chinese textbook content
            according to the system instructions.

            TEXTBOOK CONTENT:

            {self.__text}
        """
    
    def __get_dialogue_map_list(self) -> list[dict[str, str]]:
        if not self.__text.strip():
            raise ValueError("Input cannot be empty.")
        response: str = QwenClient().send_chat_request(
            system_prompt=self.__SYSTEM_PROMPT,
            user_prompt=self.__build_user_prompt()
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
        result: dict = json.loads(json_response)
        return result["dialogue"]

    def produce_dialogue_performance(self) -> None:
        max_attempts: int = 3
        synthesis_successful: bool = False
        for attempt in range(1, max_attempts+1):
            try:
                self.__client.set_speech_synthesis_output_format(
                    speechsdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3
                )
                lines: list[dict[str, str]] = self.__get_dialogue_map_list()
                character_voice_map: dict[str, str] = self.__get_character_voice_map()
                results: list = []
                for line in lines:
                    raw_dialogue = next(iter(line))
                    character = line[raw_dialogue]
                    dialogue = raw_dialogue.strip()
                    dialogue = re.sub(
                        rf"^\s*{re.escape(character)}\s*[：:]\s*",
                        "",
                        dialogue,
                    )
                    if not dialogue:
                        continue
                    self.__client.speech_synthesis_voice_name = character_voice_map[character]
                    synthesizer: speechsdk.SpeechSynthesizer = speechsdk.SpeechSynthesizer(
                        speech_config=self.__client,
                        audio_config=None
                    )
                    result = synthesizer.speak_text_async(dialogue).get()
                    if result.reason == speechsdk.ResultReason.Canceled:
                        details = result.cancellation_details

                        print("Cancellation reason:", details.reason)
                        print("Cancellation error code:", details.error_code)
                        print("Cancellation details:", details.error_details)

                        raise RuntimeError("Azure title synthesis failed.")
                    results.append(result)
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
        audio_segments: list[AudioSegment] = []
        for item in results:
            audio_segment: AudioSegment = AudioSegment.from_file(
                io.BytesIO(item.audio_data),
                format="mp3"
            )
            audio_segments.append(audio_segment)
        combined: AudioSegment = AudioSegment.empty()
        for i in range(len(audio_segments)):
            if i < len(audio_segments) - 1:
                combined += audio_segments[i] + AudioSegment.silent(duration=500)
            else:
                combined += audio_segments[i]
        combined.export(
            f"{self.__save_location}/{self.__text_name}.mp3", 
            format="mp3",
        )