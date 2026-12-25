
def word_exists(vocabulary, new_word):
    for item in vocabulary:
        if item["word"].lower().strip() == new_word["word"].lower().strip():
            return True
    return False


vocabulary = [
    {"word": "Haus", "article": "das"},
    {"word": "Buch", "article": "das"},
    {"word": "Frau", "article": "die"}
]

new_word = {"word": " HAUS ", "article": "der"}

if not word_exists(vocabulary, new_word):
    vocabulary.append(new_word)

for item in vocabulary:
    print(item["article"], item["word"])

# Aufgabe 13
# Як працює функція
# - for — перебирає словники.
# - if — порівнює слова.
# - return True — слово знайдено, пошук припиняється.
# - return False — усі словники перевірено, слово не знайдено.

from services.vocabulary_service import add_word

test_vocabulary = [
    {"word": "Haus", "article": "das"}
]

# Test 1 - Adding a new word
result = add_word(
    test_vocabulary,
    {"word": "Schule", "article": "die"}
)

assert result == True
assert len(test_vocabulary) == 2

print("Test 1 passed")

# Test 2 - Duplicate word
result = add_word(
    test_vocabulary,
    {"word": "Haus", "article": "der"}
)

assert result == False
assert len(test_vocabulary) == 2

print("Test 2 passed")


# Test 3 - Case and whitespace
result = add_word(
    test_vocabulary,
    {"word": "  HAUS  ", "article": "das"}
)

assert result == False
assert len(test_vocabulary) == 2

print("Test 3 passed")