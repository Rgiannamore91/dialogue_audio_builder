import dashscope
import hanlp
from g2pw import G2PWConverter
from transformers import AutoTokenizer, AutoModel

class DuiHua:
    def __init__(self, paragraphs: list[str], character_info: dict[str, str]):
        self.paragraphs = paragraphs
        self.character_info = character_info