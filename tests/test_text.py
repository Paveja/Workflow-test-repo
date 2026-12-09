import unittest

from app.text import slugify, word_count, shout


class TextTests(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Hello Big World"), "hello-big-world")

    def test_word_count(self):
        self.assertEqual(word_count("one two three"), 3)

    def test_shout(self):
        self.assertEqual(shout("hi"), "HI!")


if __name__ == "__main__":
    unittest.main()
