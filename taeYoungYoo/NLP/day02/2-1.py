vocabulary = ['AI', 'NLP', 'Cloud', 'Python']

print('=== Vocabulary ===')

for index, word in enumerate(vocabulary):
    print(index, '-', word)

# 2. Sentence
sentence = 'AI NLP AI Python'

print('\n=== Sentence ===')
print(sentence)

# 3. Tokenization
tokens = sentence.split()
print('\n=== Tokens ===')
print(tokens)

# 4. Word Count
print('\n=== Word Count ===')
counts = []

for word in vocabulary:
    count = tokens.count(word)
    print(word, '-', count)
    counts.append(count)

# 5. Bag of Words Vector
bow_vector = counts

print('\n=== Bag of Words Vector ===')
print(bow_vector)

# 6. Vector 해석
print('\n=== Vector Interpretation ===')

for index, word in enumerate(vocabulary):
    print(
        "Vector[", index, "]",
        "→",
        word,
        "→",
        bow_vector[index]
    )