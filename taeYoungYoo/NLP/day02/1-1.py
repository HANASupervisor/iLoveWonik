text = 'AI NLP Python'

print("Text:")
print(text)

# 2. Tokenization
tokens= text.split()

print(tokens)


# 3. Feature
features = ["AI", "NLP", "Cloud", "Python"]
print(features)

# 4. Vector만들기
vector = []

for feature in features:
    if feature in tokens:
        vector.append(1)
    else:
        vector.append(0)

# 5. 결과
print(vector)

print("Feature -> value")

for feature, value in zip(features, vector):
    print(feature, value)