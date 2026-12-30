from konlpy.tag import Okt
okt = Okt()

sentences = [
    '나는 자연어 처리를 공부하고 있습니다.',
    "오늘은 날씨가 정말 좋네요",
    "인공지능은 우리 생활을 바꾸고 있습니다.",
    "나는 밥을 먹는다.",
    "나는 공부를 하는 중이다.",
    '공부를 하면서 코딩을 하는 중에 친구에게 전화가 왔었다.'
]

for i, sentence in enumerate(sentences, 1):
    print(f"문장 {i}: {sentence}")
    print(f" morphs:: {okt.morphs(sentence)}")
    print(f"  pos  : {okt.pos(sentence)}")
    print()