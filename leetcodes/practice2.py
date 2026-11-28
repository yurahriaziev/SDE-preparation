# autocomplete
# addWords(str)
# getSuggestions(pref, k)
    # return top k frequent words

class Solution:
    def __init__(self):
        self.system_words = {}

    def add_words(self, str):
        if str not in self.system_words.keys():
            self.system_words[str] = 1
        else:
            self.system_words[str] += 1

    def get_suggestions(self, pref, k):
        if not pref:
            return []
        
        results = []

        for word in self.system_words:
            if word.startswith(pref):
                results.append({word: self.system_words[word]})

        sorted(results, key=lambda x: (-x[1], x[0]))
        return results[:k]
