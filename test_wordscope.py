import os
import tempfile
import unittest

import wordscope


class WordScopeTests(unittest.TestCase):
    def test_words_strips_punctuation(self):
        self.assertEqual(wordscope.words("Hello, (World)! -- don't"),
                         ["hello", "world", "don't"])

    def test_top_words(self):
        items = wordscope.words("the cat the dog a cat ant")
        self.assertEqual(wordscope.top_words(items, 2), [("cat", 2), ("ant", 1)])
        self.assertEqual(wordscope.top_words(items, 1, skip=set()), [("cat", 2)])

    def test_compare(self):
        self.assertEqual(wordscope.compare(["a", "b"], ["b", "c"]), ({"b"}, {"a"}, {"c"}))

    def test_summary_and_empty_text(self):
        self.assertEqual(wordscope.summary(["one three", "one"]),
                         {"lines": 2, "words": 3, "unique": 2, "longest": "three"})
        self.assertEqual(wordscope.summary([])["longest"], "")
        self.assertEqual(wordscope.bar_chart([]), [])

    def test_bar_chart(self):
        self.assertEqual(wordscope.bar_chart([("hi", 2), ("yo", 1)], width=4),
                         ["hi           #### 2", "yo           ## 1"])

    def test_read_lines(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "t.txt")
            with open(path, "w") as file:
                file.write("a\nb\n")
            self.assertEqual(wordscope.read_lines(path), ["a", "b"])
            with self.assertRaises(FileNotFoundError):
                wordscope.read_lines(path + "x")


if __name__ == "__main__":
    unittest.main()
