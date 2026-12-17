
def analyze_sentence(sentence):
    words = sentence.lower().split()
    word_count = len(words)

    if not words:
        return 0, "", {}

    longest_word = max(words, key=len)

    frequency = {}

    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    return word_count, longest_word, frequency


sentence = input("Enter a sentence: ")

count, longest, frequency = analyze_sentence(sentence)

print("\n===== SENTENCE ANALYSIS =====")
print("Total words:", count)
print("Longest word:", longest)
print("Word frequency:")

for word, times in frequency.items():
    print(word, ":", times)
