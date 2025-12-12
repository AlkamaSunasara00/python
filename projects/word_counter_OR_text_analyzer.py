text = input("Enter your paragraph :  ")


words = text.split()

word_count = len(words)

char_count = len(text)

sentence_count = text.count('.')+ text.count('!')+ text.count('?')

print('words',word_count)
print("characters",char_count)
print("sentence",sentence_count)

