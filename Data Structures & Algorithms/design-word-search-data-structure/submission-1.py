class WordDictionary:

    def __init__(self):
        self.children = {}
        self.end_of_word = False

    def addWord(self, word: str) -> None:
        ptr = self
        for letter in word:
            if letter not in ptr.children:
                ptr.children[letter] = WordDictionary()
            ptr = ptr.children[letter]
        ptr.end_of_word = True

    def search(self, word: str) -> bool:
        def dfs(node, idx):
            if idx == len(word):
                return node.end_of_word 

            letter = word[idx]
            idx += 1

            if letter == '.':
                for search_letter in node.children:
                    if dfs(node.children[search_letter], idx):
                       return True
                return False 

            if letter in node.children:
                return dfs(node.children[letter], idx)

            return False

        return dfs(self, 0)
