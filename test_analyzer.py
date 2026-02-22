import unittest
from analyzer import (
    count_lines,
    count_words,
    count_characters,
    average_words_per_line,
    most_common_words,
    longest_line,
    shortest_line,
    analyze,
)

SAMPLE_TEXT = """The quick brown fox jumps over the lazy dog.
The dog barked at the fox.
It was a sunny day."""


class TestCountLines(unittest.TestCase):
    def test_multiple_lines(self):
        self.assertEqual(count_lines(SAMPLE_TEXT), 3)

    def test_single_line(self):
        self.assertEqual(count_lines("hello world"), 1)

    def test_empty_string(self):
        self.assertEqual(count_lines(""), 0)


class TestCountWords(unittest.TestCase):
    def test_normal_text(self):
        self.assertEqual(count_words(SAMPLE_TEXT), 20)

    def test_single_word(self):
        self.assertEqual(count_words("hello"), 1)

    def test_empty_string(self):
        self.assertEqual(count_words(""), 0)


class TestCountCharacters(unittest.TestCase):
    def test_normal_text(self):
        self.assertEqual(count_characters("hello"), 5)

    def test_includes_whitespace(self):
        self.assertEqual(count_characters("hi there"), 8)

    def test_empty_string(self):
        self.assertEqual(count_characters(""), 0)


class TestAverageWordsPerLine(unittest.TestCase):
    def test_normal_text(self):
        # 20 words / 3 lines = 6.7
        self.assertEqual(average_words_per_line(SAMPLE_TEXT), 6.7)

    def test_single_line(self):
        self.assertEqual(average_words_per_line("one two three"), 3.0)

    def test_empty_string(self):
        self.assertEqual(average_words_per_line(""), 0.0)


class TestMostCommonWords(unittest.TestCase):
    def test_returns_correct_top_words(self):
        result = most_common_words(SAMPLE_TEXT, n=3)
        # "the" appears 4 times in SAMPLE_TEXT
        self.assertEqual(result[0][0], "the")
        self.assertEqual(result[0][1], 4)
        self.assertEqual(len(result), 3)

    def test_strips_punctuation(self):
        text = "hello! hello. hello? world"
        result = most_common_words(text, n=1)
        self.assertEqual(result[0], ("hello", 3))

    def test_case_insensitive(self):
        text = "The the THE"
        result = most_common_words(text, n=1)
        self.assertEqual(result[0], ("the", 3))

    def test_empty_string(self):
        result = most_common_words("", n=5)
        self.assertEqual(result, [])


class TestLongestLine(unittest.TestCase):
    def test_finds_longest(self):
        result = longest_line(SAMPLE_TEXT)
        self.assertEqual(result, "The quick brown fox jumps over the lazy dog.")

    def test_empty_string(self):
        self.assertEqual(longest_line(""), "")


class TestShortestLine(unittest.TestCase):
    def test_finds_shortest(self):
        result = shortest_line(SAMPLE_TEXT)
        self.assertEqual(result, "It was a sunny day.")

    def test_skips_blank_lines(self):
        text = "short\n\nthis is longer"
        self.assertEqual(shortest_line(text), "short")

    def test_empty_string(self):
        self.assertEqual(shortest_line(""), "")


class TestAnalyze(unittest.TestCase):
    def test_returns_all_keys(self):
        result = analyze(SAMPLE_TEXT)
        expected_keys = {
            "lines", "words", "characters",
            "avg_words_per_line", "most_common",
            "longest_line", "shortest_line",
        }
        self.assertEqual(set(result.keys()), expected_keys)

    def test_values_are_consistent(self):
        result = analyze("hello world")
        self.assertEqual(result["lines"], 1)
        self.assertEqual(result["words"], 2)
        self.assertEqual(result["characters"], 11)


if __name__ == "__main__":
    unittest.main()
