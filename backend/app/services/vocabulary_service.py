def find_word(vocabulary, word):
    for item in vocabulary:
        if item["word"].strip().lower() == word.strip().lower():
            return item
    return None


def search_words(vocabulary, query):
    clean_query = query.strip().lower()

    if not clean_query:
        return []
    
    results = []

    for item in vocabulary:
        if clean_query in item["word"].lower():
            results.append(item)
    return results

def add_word(vocabulary, new_word):
    if not isinstance(new_word, dict):
        return False

    word = new_word.get("word")

    if not isinstance(word, str) or not word.strip():
        return False

    if find_word(vocabulary, word) is not None:
        return False

    vocabulary.append(new_word)
    return True

def find_word_by_id(vocabulary, word_id):
    for item in vocabulary:
        if item.get("id") == word_id:
            return item
    return None
