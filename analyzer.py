from collections import Counter


def count_lines(text):
    """Return the number of lines in the text."""
    return len(text.splitlines())


def count_words(text):
    """Return the total number of words in the text."""
    return len(text.split())


def count_characters(text):
    """Return the number of characters (including whitespace)."""
    return len(text)


def average_words_per_line(text):
    """Return the average number of words per line, rounded to 1 decimal."""
    lines = text.splitlines()
    if not lines:
        return 0.0
    total_words = sum(len(line.split()) for line in lines)
    return round(total_words / len(lines), 1)


def most_common_words(text, n=10):
    """Return the n most common words as a list of (word, count) tuples.

    Words are lowercased. Punctuation is stripped from the edges of each word.
    """
    words = text.lower().split()
    cleaned = [word.strip(".,!?;:\"'()-[]{}") for word in words]
    cleaned = [word for word in cleaned if word]
    counts = Counter(cleaned)
    return counts.most_common(n)


def longest_line(text):
    """Return the longest line (by character count). Empty string if no lines."""
    lines = text.splitlines()
    if not lines:
        return ""
    return max(lines, key=len)


def shortest_line(text):
    """Return the shortest non-empty line. Empty string if no lines."""
    lines = [line for line in text.splitlines() if line.strip()]
    if not lines:
        return ""
    return min(lines, key=len)


def analyze(text):
    """Run all analyses and return results as a dictionary.

    This is the main entry point. It calls all the small functions above
    and bundles everything into one result.
    """
    return {
        "lines": count_lines(text),
        "words": count_words(text),
        "characters": count_characters(text),
        "avg_words_per_line": average_words_per_line(text),
        "most_common": most_common_words(text),
        "longest_line": longest_line(text),
        "shortest_line": shortest_line(text),
    }
