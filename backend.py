from dui_hua import DuiHua
from duan_wen import DuanWen

class BackEnd:
    def __init__(self):
        self.__text: str
        self.__text_name: str
        self.__save_location: str
        self.__has_narration: bool
        self.__has_title: bool
        self.__character_info: dict[str, str]
        self.__reject_pile: list[str] = [
                "Microsoft Server Speech Text to Speech Voice (zh-CN-henan, YundengNeural)",
                "Microsoft Server Speech Text to Speech Voice (zh-CN-shaanxi, XiaoniNeural)",
                "Microsoft Server Speech Text to Speech Voice (zh-CN-shandong, YunxiangNeural)",
                "Microsoft Server Speech Text to Speech Voice (zh-CN-sichuan, YunxiNeural)",
                "Microsoft Server Speech Text to Speech Voice (zh-CN, XiaoshuangMultilingualNeural)",
                "Microsoft Server Speech Text to Speech Voice (zh-CN, XiaoshuangNeural)",
                "Microsoft Server Speech Text to Speech Voice (zh-CN, XiaoxiaoDialectsNeural)",
                "Microsoft Server Speech Text to Speech Voice (zh-CN, XiaoyiNeural)",
                "Microsoft Server Speech Text to Speech Voice (zh-CN, XiaoyouMultilingualNeural)",
                "Microsoft Server Speech Text to Speech Voice (zh-CN, XiaoyouNeural)",
                "Microsoft Server Speech Text to Speech Voice (zh-CN, YunxiaNeural)",
                "zh-CN-Bo:MAI-Voice-2-Flash",
                "zh-CN-Bo:MAI-Voice-2.1-Flash",
                "zh-CN-Bo:MAI-Voice-2.1",
                "zh-CN-Bo:MAI-Voice-2",
                "zh-CN-Grant:MAI-Voice-2.1-Flash",
                "zh-CN-Grant:MAI-Voice-2.1",
                "zh-CN-Harper:MAI-Voice-2.1-Flash",
                "zh-CN-Harper:MAI-Voice-2.1",
                "zh-CN-Lan:MAI-Voice-2-Flash",
                "zh-CN-Lan:MAI-Voice-2.1",
                "zh-CN-Lan:MAI-Voice-2.1-Flash",
                "zh-CN-Lan:MAI-Voice-2",
                "zh-CN-Maroonallegro:DragonHDOmniLatestNeural",
                "zh-CN-Mei:MAI-Voice-2-Flash",
                "zh-CN-Mei:MAI-Voice-2.1-Flash",
                "zh-CN-Mei:MAI-Voice-2.1",
                "zh-CN-Mei:MAI-Voice-2",
                "zh-CN-Wei:MAI-Voice-2-Flash",
                "zh-CN-Wei:MAI-Voice-2.1-Flash",
                "zh-CN-Wei:MAI-Voice-2.1",
                "zh-CN-Wei:MAI-Voice-2",
                "zh-CN-Xiaoshuang:DragonHDFlashLatestNeural",
                "zh-CN-Xiaoshuang:DragonLatestNeural",
                "zh-CN-Xiaoyi:DragonHDFlashLatestNeural",
                "zh-CN-Xiaoyou:DragonHDFlashLatestNeural",
                "zh-CN-Xiaoyou:DragonLatestNeural",
                "zh-CN-Xiaoyue:DragonHDOmniLatestNeural",
                "zh-CN-Yunxia:DragonHDFlashLatestNeural",
            ] 
        self.__options: list[str] = [
                "zh-CN-liaoning",
                "zh-CN-shandong",
                "zh-CN-henan",
                "zh-CN-shaanxi",
                "zh-CN-shanxi",
                "zh-CN-sichuan",
                "zh-CN-anhui",
                "zh-CN-hunan",
                "zh-CN-gansu",
                "zh-CN-guangxi",
                "zh-CN",
                "zh_TW"
            ]
    
    @property
    def text(self) -> str:
        return self.__text
    
    @text.setter
    def text(self, text: str) -> None:
        self.__text = text

    @property
    def text_name(self) -> str:
        return self.__text_name

    @text_name.setter
    def text_name(self, text_name: str) -> None:
        self.__text_name = text_name

    @property
    def save_location(self) -> str:
        return self.__save_location

    @save_location.setter
    def save_location(self, save_location: str) -> None:
        self.__save_location = save_location

    @property
    def has_narration(self) -> bool:
        return self.__has_narration

    @has_narration.setter
    def has_narration(self, has_narration: bool) -> None:
        self.__has_narration = has_narration

    @property
    def has_title(self) -> bool:
        return self.__has_title

    @has_title.setter
    def has_title(self, has_title: bool) -> None:
        self.__has_title = has_title
    
    @property
    def character_info(self) -> dict[str, str]:
        return self.__character_info

    @character_info.setter
    def character_info(self, character_info: dict[str, str]) -> None:
        self.__character_info = character_info

    def produce_dui_hua_performance(self) -> None:
        dui_hua = DuiHua(
            text=self.__text,
            text_name=self.__text_name,
            save_location=self.__save_location,
            has_narration=self.__has_narration,
            reject_pile=self.__reject_pile,
            options=self.__options,
            character_info=self.__character_info,
        )
        dui_hua.produce_dialogue_performance()

    def produce_duanwen_narration(self) -> None:
        duan_wen = DuanWen(
            text=self.__text,
            text_name=self.__text_name,
            save_location=self.__save_location,
            has_title=self.__has_title,
            reject_pile=self.__reject_pile,
            options=self.__options,          
        )
        duan_wen.produce_duan_wen_narration()