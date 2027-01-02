from services.vocabulary_service import find_word_by_id

vocabulary = [
    {
        "id": 1,
        "word": "Bank",
        "article": "die",
        "translation": "банк"
    },
    {
        "id": 2,
        "word": "Bank",
        "article": "die",
        "translation": "лавка"
    }
]

# Test 1 - Find first meaning
assert find_word_by_id(vocabulary, 1) == vocabulary[0]
print("Test 1 passed")

# Test 2 - Find second meaning
assert find_word_by_id(vocabulary, 2) == vocabulary[1]
print("Test 2 passed")

# Test 3 - Unknown ID
assert find_word_by_id(vocabulary, 99) is None
print("Test 3 passed")

# Test 4 - Missing ID
test_vocabulary = [
    {"word": "Haus"},
    {"id": 2, "word": "Bank"}
]

assert find_word_by_id(test_vocabulary, 2) == test_vocabulary[1]
print("Test 4 passed")

print("All 4 tests passed")