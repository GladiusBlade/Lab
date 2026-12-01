def shorten(text):
    while '(' in text and ')' in text:
        left = text.rfind('(')
        right = text.find(')', left)
        text = text[:left] + text[right + 1:]
    return text


text = input("Введите текст: ")
print(shorten(text))