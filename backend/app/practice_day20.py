
from services.vocabulary_service import add_word

vocabulary = [{"word": "Haus", "article": "das"}]

# Test 1 - Empty word
assert add_word(vocabulary, {"word": ""}) is False
print("Test 1 passed")

# Test 2 - Whitespace
assert add_word(vocabulary, {"word": "   "}) is False
print("Test 2 passed")

# Test 3 - Missing word
assert add_word(vocabulary, {}) is False
print("Test 3 passed")

# Test 4 - Invalid data type
assert add_word(vocabulary, {"word": 123}) is False
print("Test 4 passed")

# Test 5 - None value
assert add_word(vocabulary, {"word": None}) is False
print("Test 5 passed")

# Test 6 - Invalid record
assert add_word(vocabulary, "Auto") is False
print("Test 6 passed")

# Test 7 - Duplicate word
assert add_word(vocabulary, {"word": " HAUS "}) is False
assert vocabulary == [{"word": "Haus", "article": "das"}]
print("Test 7 passed")

# Test 8 - Valid word
assert add_word(vocabulary, {"word": "Auto", "article": "das"}) is True
assert len(vocabulary) == 2
assert vocabulary[1] == {"word": "Auto", "article": "das"}
print("Test 8 passed")

print("All 8 tests passed")
