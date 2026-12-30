import ollama

review = '연출은 좋았지만 중간 부분이 조금 지루했어요.'

zero_shot_prompt = f"""
다음 영화 리뷰의 감성을 
긍정 / 부정 / 중립 중 하나로 분류해주세요.

리뷰:
{review}

감성:
"""

zero_response = ollama.chat(
    model='llama3.2',
    messages = [
        {
            'role': 'user',
            'content': zero_shot_prompt
        }
    ]
)

zero_result = zero_response['message']['content']
print(zero_result)