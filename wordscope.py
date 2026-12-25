"""Text statistics built with strings, sets and dictionaries."""

STOP_WORDS = {"a", "an", "and", "are", "as", "at", "in", "is", "it", "of",
              "on", "or", "the", "to", "was", "with"}


def read_lines(path):
    with open(path, "r", encoding="utf-8") as file:
        return [line.rstrip("\n") for line in file.readlines()]


def words(text):
    """Lower-case words with the punctuation around them removed."""
    result = []
    for piece in text.lower().split():
        word = piece.strip(".,;:!?\"'()[]-")
        if word:
            result.append(word)
    return result


def count_words(items):
    counts = {}
    for word in items:
        counts[word] = counts.get(word, 0) + 1
    return counts


def top_words(items, limit=5, *, skip=STOP_WORDS):
    """The most frequent words as (word, count), ties in A-Z order."""
    counts = count_words(word for word in items if word not in skip)
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:limit]


def compare(first, second):
    """Shared words, then words found only in the first and only in the second."""
    a, b = set(first), set(second)
    return a & b, a - b, b - a


def summary(lines):
    items = words("\n".join(lines))
    return {
        "lines": len(lines),
        "words": len(items),
        "unique": len(set(items)),
        "longest": max(items, key=len) if items else "",
    }


def bar_chart(pairs, width=20):
    if not pairs:
        return []
    biggest = max(count for _, count in pairs)
    return [f"{word:<12} {'#' * max(1, count * width // biggest)} {count}"
            for word, count in pairs]
