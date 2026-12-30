import ollama

text = """
최유진은 Cloud Next에서
Cloud Architect로 근무하고 있습니다.
"""

prompt = f"""
다음 문장에서
이름, 회사, 직무를 추출하세요.

아래 Example의 출력 형식을 따르세요.

[Example 1]

Text:
김민수는 ABC Tech에서
AI Engineer로 근무합니다.

Output:
이름: 김민수
회사: ABC Tech
직무: AI Engineer


[Example 2]

Text:
박서연은 XYZ Labs에서
Data Scientist로 일합니다.

Output:
이름: 박서연
회사: XYZ Labs
직무: Data Scientist


[New Input]

Text:
{text}

Output:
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
print(result)