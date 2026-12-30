import ollama

prompt = """
다음 고객 문의를
배송 / 결제 / 환불 중 하나로 분류하세요.

아래 Example의 분류 기준을 참고하세요.

[Example 1]
문의:
배송 예정일이 지났는데 상품을 받지 못했습니다.
Category: 배송

[Example 2]
문의:
카드 승인이 계속 실패합니다.
Category: 결제

[Example 3]
문의:
제품을 반품하고 결제 금액을 돌려받고 싶습니다.
Category: 환불

[Example 4]
문의:
결제는 완료되었는데 일주일째 상품이 도착하지 않았습니다.
Category: 배송

[New Input]
문의:
카드 결제는 됐는데 배송 예정일이 지났습니다.

Category만 출력하세요.
"""

response = ollama.chat(
    model='llama3.2',
    messages=[
        {
            'role': 'user',
            'content': prompt
        }
    ]
)

result = response['message']['content']

print('분류 결과:')
print(result)