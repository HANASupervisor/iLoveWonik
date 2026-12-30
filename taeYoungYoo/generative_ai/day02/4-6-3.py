import ollama

# 공통  input
review = '연출은 좋았지만 중간 부분이 조금 지루했어요.'

# 1. Zero shot Prompt
zero_shot_prompt = f"""
다음 영화 리뷰의 감성을 
긍정 / 부정 / 중립 중 하나로 분류해주세요.

리뷰:
{review}

감성:
"""

# 2. Few-shot Prompt
few_shot_prompt = f"""
다음 예제를 참고하여 영화 리뷰의 감성을
긍정 / 부정 / 중립 중 하나로 분류해주세요.

[Example 1]
리뷰: 영화가 정말 재미있고 감동적이었어요.
감성: 긍정

[Example 2]
리뷰: 스토리가 너무 지루하고 연기도 아쉬웠어요.
감성: 부정

[Example 3]
리뷰: 볼 만했지만 특별히 인상적이지는 않았어요.
감성: 중립

[New Input]
리뷰:
{review}

감성:
"""

# 3. Zero-shot 실행
zero_response = ollama.chat(
    model='llama3.2',
    messages=[
        {
            'role': 'user',
            'content': zero_shot_prompt
        }
    ]
)

# 4. Few-shot 실행
few_response = ollama.chat(
    model='llama3.2',
    messages=[
        {
            'role': 'user',
            'content': few_shot_prompt
        }
    ]
)

print('zero result')
zero_result = zero_response['message']['content']
print(zero_result)


print()
few_result = few_response['message']['content']
print('few result')
print(few_result)