import ollama

text = """
최유진은 Cloud Next에서
Cloud Architect로 근무하고 있습니다.
"""

prompt = f"""
다음 문장에서 이름, 회사, 직무를 추출하세요.

정보가 없는 경우 추측하지 말고
"정보 없음"이라고 작성하세요.

아래 Example과 동일한 JSON 형식으로 출력하세요.

[Example 1]

Text:
김민수는 ABC Tech에서 AI Engineer로 근무합니다.

Output:
{{
    "name": "김민수",
    "company": "ABC Tech",
    "job": "AI Engineer"
}}


[Example 2]

Text:
박서연은 XYZ Labs에서 Data Scientist로 일합니다.

Output:
{{
    "name": "박서연",
    "company": "XYZ Labs",
    "job": "Data Scientist"
}}


[New Input]

Text:
{text}

Output:
"""

response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print(response["message"]["content"])