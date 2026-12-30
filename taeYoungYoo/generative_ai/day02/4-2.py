import ollama

# 새로운 리뷰
review = '연출은 좋았지만 중간 부분이 지루했어요.'

# Few-shot Prompt
prompt =f"""
다음 예제를 참고하여
영화 리뷰의 감성을 분류해주세요.

감성은 긍정 / 부정 / 중립 중 하나입니다.

출력 형식:
감성: 긍정/부정/중립

[Example 1]
리뷰: 영화가 정말 재미있고 감동적이었어요.
감성: 긍정

[Example 2]
리뷰: 스토리가 너무 지루하고 연기도 아쉬웠어요.
감성: 부정

[Example 3]
리뷰: 볼 만했지만 특별히 인상적이지는 않았어요.
감성: 중립

[새로운 리뷰]
리뷰: {review}

감성:
"""

response = ollama.chat(
    model='llama3.2',
    messages=[
        {
            "role": 'user',
            "content": prompt
        }
    ]
)

result = response['message']['content']

print("입력 리뷰:")
print(review)

print("\n분류 결과:")
print(result)