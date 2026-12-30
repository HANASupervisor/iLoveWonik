from collections import Counter

# 1. Sentence 준비
sentence = 'AI NLP AI Python'

# 2. Tokenization
tokens = sentence.split()

# 3. Word Count
counts = Counter(tokens)

# 4. vocabulary
vocabulary = ["AI", "NLP", "Cloud", "Python"]

# 5. Vocabulary 기준 Count 확인
for word in vocabulary:
    print(word, ":", counts[word])

# 6. Bag of Words Vector
bow_vector = [counts[word] for word in vocabulary]

print("BoW Vector:", bow_vector)