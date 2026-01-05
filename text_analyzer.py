def count_words(text):
    """Подсчитывает количество слов в тексте"""
    words = text.split()
    return len(words)

def count_lines(text):
    """Подсчитывает количество строк в тексте"""
    lines = text.split('\n')
    return len(lines)

def count_characters(text):
    """Подсчитывает количество символов (без пробелов)"""
    return len(text.replace(" ", "").replace("\n", ""))

def extract_keywords(text, n=5):
    """Возвращает n самых частых слов"""
    words = text.lower().split()
    word_count = {}

    for word in words:
        if len(word) > 3:  # Игнорируем короткие слова
            word_count[word] = word_count.get(word, 0) + 1

    sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
    return [word for word, count in sorted_words[:n]]

def text_statistics(text):
    """Полная статистика текста"""
    return {
        'words': count_words(text),
        'characters': count_characters(text),
        'sentiment': analyze_sentiment(text)
    }
