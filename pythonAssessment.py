import re
from collections import Counter

ARTICLE_FILE = "article.txt"

def read_article(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def get_words(text):
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text.lower())


def count_specific_word(text, word):
    """Count how many times `word` appears in `text` (case-insensitive, whole words only).

    Returns 0 if there are no matches.
    """
    search_word = word.strip().lower()
    if not search_word:
        return 0
    return get_words(text).count(search_word)


def identify_most_common_word(text):
    """Return the most common word in `text` as a string, or None for an empty string."""
    words = get_words(text)
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text):
    """Return the average word length (punctuation excluded) as a float.

    Returns 0 for an empty string.
    """
    words = get_words(text)
    if not words:
        return 0
    total_letters = sum(len(word.replace("'", "")) for word in words)
    return total_letters / len(words)


def count_paragraphs(text):
    """Count paragraphs, where paragraphs are blocks of text separated by empty lines.

    Returns 1 for an empty string.
    """
    if not text.strip():
        return 1
    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    return len(paragraphs)


def count_sentences(text):
    """Count sentences, which end with a period, exclamation mark or question mark.

    Returns 1 for an empty string.
    """
    if not text.strip():
        return 1
    endings = re.findall(r"[.!?]+(?=\s|$|[\"')\]])", text.strip())
    return len(endings)


def main():
    try:
        article = read_article(ARTICLE_FILE)
    except FileNotFoundError:
        print(f"Could not find '{ARTICLE_FILE}'. Save the news article in this folder with that name.")
        return

    print("=== News Article Analysis ===\n")

    # 1. Count a specific word
    search_word = input("Enter a word to count in the article: ")
    word_count = count_specific_word(article, search_word)
    print(f"The word '{search_word}' appears {word_count} time(s).\n")

    # 2. Most common word
    most_common = identify_most_common_word(article)
    print(f"The most common word is: {most_common}\n")

    # 3. Average word length
    average_length = calculate_average_word_length(article)
    print(f"The average word length is: {average_length:.2f} characters\n")

    # 4. Paragraphs
    paragraph_count = count_paragraphs(article)
    print(f"The number of paragraphs is: {paragraph_count}\n")

    # 5. Sentences
    sentence_count = count_sentences(article)
    print(f"The number of sentences is: {sentence_count}")


if __name__ == "__main__":
    main()