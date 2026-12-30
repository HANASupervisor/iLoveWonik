import ollama

print("=== Local AI Chat ===")
print('종료하려면 "exit"를 입력하세요')

while True:
    prompt = input("You: ")

    if prompt == 'exit':
        print('Chat을 종료합니다.')
        break

    response = ollama.chat(
        model="qwen3.8",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    print("AI:", response["message"]["content"])