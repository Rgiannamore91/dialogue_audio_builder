from duan_wen import DuanWen
from dui_hua import DuiHua

def main():
    text: str = """
第一课 1: 57歲男性，新病人初診

（互相介绍）

王钧：请问医生，你说普通话吗？

实习医生：说的不是很好，我是实习医生，有甚么我可以帮你的？

王钧：请问门诊的挂号处在哪里？

实习医生：在前西右转，先经过药局，护理室，再通过化验室和放射科，你会看到大厅，就在大厅的右边，我带你去，你带了身分证和保险卡吗？

王钧：都带了。

实习医生：你听得懂我的普通话吗？

王钧：没问题，我好像走错人口，刚才不小心还走到太平间附近。


实习医生：我猜你是从住院部的大门进来，门诊部有另一个入口。

王钧：我挂完号了，请问内科在哪里？

实习医生：内科和小儿科在二楼，三楼是外科和妇产科，其他专科在四楼，我正好要去小儿科，请跟我来。

王钧：谢谢，我可以问你一些问题吗？请问医院有翻译吗？

实习医生：今天正好只有会广东话翻译，不过有会说普通话医学院学生当义工，请问你今天要见的家庭医生是谁？

王钧：是内科马医生。

实习医生：哦，马医生普通话和广东话都很棒，你应该不需要翻译。

实习医生： 周护士，他是马医生新病人，马医生是他的家庭医生。

周护士： 你好，请问你叫什么名字？今年几岁？你的生日是哪天？

王钧：我叫王钧，今年五十七岁，生日是八月十九号，一九五七年。

周护士：你预约是两点半，我先帮你量身高和体重。

王钧：要脱鞋吗？

周护士：不用，现在帮你量血压，脉搏和体温。

周护士：请跟我到五号诊疗室。等一下，请你把衣服和裤子脱下，只留内裤，穿上这件检查用的袍子，开口向后，马医生等一会儿会来。

马医生：你好，我是马医生，请问你说甚么语言，普通话，广东话还是英语？

王钧：普通话·

马医生：第一次见面，请问你今天哪里不舒服？
王钧：我没有哪里特别不舒服，我是来做健康检查。

（体检）

马医生： 那我们开始吧。请抬起你的头，请你的眼晴跟着笔尖动，但是脖子不要转。

马医生：现在我要用耳镜检查你的耳朵，如果哪里不舒服请跟我讲。

马医生： 现在张开嘴，伸出舌头，说「啊」。让我看看你喉咙。

马医生： 你颈部的淋巴腺摸起来有一点点肿•下面跟着我做，耸肩膀，举起手臂，弯腰，背打直，穹腿，抬起脚，现在请把脚趾指向天花板。

王钧：我的右膝盖不太灵活，右腿肌肉比较弱。

马医生：没问题，接下来我要用听诊器检查你的胸腔，主要是检查心和肺的功能。请用嘴巴呼吸，不要用鼻子。

马医生：接下来我要检查你的腹部，主要是检查肠和胃的功能·

王钧：我的阑尾已经割掉了。肝和肾也检查吗？

马医生：那要验血，接下来我要检查你的摄护腺和肛门，我的手指会伸进去，会有一些不舒
服，请忍耐一下。

马医生： 我检查完了。

王钧：这个检查医疗保险会包括吗？病人的自付部分是多少？

马医生： 这是疾病预防检查，医疗保险应该包括，病人可能不需自付，不过每家医疗保险制度都不一样，如果你没有医疗保险，或者不能负担费用的话，有一些社会服务的项目会帮你。如果你不放心，我请社工帮你查一下。

马医生： 你还有什么问题吗？
    """
    character_info ={
        "王钧": "Male",
        "实习医生": "Female",
        "周护士": "Female",
        "马医生": "Male"
    }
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
    dui_hua = DuiHua(
        text=text,
        text_name="第一课 01: 57歲男性，新病人初診",
        save_location="/Users/ryan/Documents/git/dialogue_audio_builder/tests",
        has_narration=True,
        reject_pile=reject_pile,
        options=options,
        character_info=character_info,
    )
    dui_hua.produce_dialogue_performance()

if __name__ == '__main__':
    main()