text = input("Введите текст: ")

sentences = []
sentence = ""

for symbol in text:
    sentence += symbol

if symbol == "." or symbol == "!" or symbol == "?":
    sentences.append(sentence.strip())
    sentence = ""
for s in sentences:
    print(s)

print("Предложений в тексте:", len(sentences))