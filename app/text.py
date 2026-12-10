"""Small text helpers used by the workflow test cases."""


def slugify(text):
    return "-".join(text.lower().split())


def word_count(text):
    return len(text.split())


def shout(text):
    return text.upper() + "!"
# lint check   
