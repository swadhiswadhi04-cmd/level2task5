import string

text = input("Enter a sentence: ").lower()

text = text.translate(str.maketrans("", "", string.punctuation))

words = text.split()

word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1

for word in sorted(word_count):
    print(word, ":", word_count[word])
