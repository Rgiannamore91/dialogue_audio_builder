from duan_wen import DuanWen

def main():
    text: str = """
        杞人忧天
        杞国有一个人，成天担心天会塌下来，愁得吃
        不好、睡不好，什么事情也干不下去。邻居看
        他这个样子，开导他说：“天是由大气聚集而
        成的，怎么会塌下来呢？”这人听了邻居的话，
        心里还是不踏实，又担心太阳、月亮和星星会
        掉下来。
    """
    reject_pile = [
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
    options: list = [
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
    duan_wen: DuanWen = DuanWen(
        text=text,
        text_name="杞人忧天",
        save_location="/Users/ryan/Documents/git/dialogue_audio_builder/tests",
        has_title=True,
        reject_pile=reject_pile,
        options=options
    )
    duan_wen.produce_duan_wen_narration()

if __name__ == '__main__':
    main()