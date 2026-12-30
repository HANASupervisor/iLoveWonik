import re

# Step 1. Raw Text
text = "나는 자연어 처리를 공부합니다"

print(f'Text: {text}')

tokens = text.split()
print("\nTokens:")
print(tokens)


print('\nTokens:')
print(tokens)

for token in tokens:
    print(token)

print("\n 첫 번째 Token:")
print(tokens[0])