class WordDictionary:
    class TrieNode:
        def __init__(self):
            self.children = {}
            self.is_word = False


    def __init__(self):
        self.trie_root = self.TrieNode()
        

    def addWord(self, word: str) -> None:
        trie_node = self.trie_root

        for char in word:
            if char not in trie_node.children:
                trie_node.children[char] = self.TrieNode()
            trie_node = trie_node.children[char]
        trie_node.is_word = True
        

    def search(self, word: str) -> bool:

        def _search(index, parent_trie_node):
            if index == len(word):
                return parent_trie_node.is_word
            current_char = word[index]
            if current_char == '.':
                for char_keys in parent_trie_node.children.keys():
                    return _search(index+1, parent_trie_node.children[char_keys])
            else:
                if current_char not in parent_trie_node.children:
                    return False
                return _search(index+1, parent_trie_node.children[current_char])
            return False
        return _search(0,self.trie_root)

        
