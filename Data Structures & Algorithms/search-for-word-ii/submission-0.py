class Solution:
    class TrieNode:
        def __init__(self):
            self.children = {}
            self.word = None
            
    def findWords(self, board: list[List[str]], words: list[str]) -> List[str]:
        if board is None or words is None:
            return []
        
        trie_root = self._build_trie(words)

        num_rows, num_cols = len(board), len(board[0])

        found_words = set()

        for row in range(num_rows):
            for col in range(num_cols):
                self._search_from_cell(row, col, board, found_words, trie_root)
        return list(found_words)



    def _search_from_cell(self,row, col, board, found_words, trie_node):

        current_char = board[row][col]

        if current_char not in trie_node.children:
            return
        trie_node = trie_node.children[current_char]

        if trie_node.word is not None:
            found_words.add(trie_node.word)
            trie_node.word = None
        
        
        board[row][col] = '#'
        for row_offset,col_offset in [(0,1), (1,0), (0,-1),(-1,0)]:
            new_row = row + row_offset
            new_col = col + col_offset

            if 0 <= new_row < len(board) and 0 <= new_col < len(board[0]) and board[new_row][new_col] != '#':
                self._search_from_cell(new_row, new_col, board, found_words, trie_node)
        board[row][col] = current_char   





    def _build_trie(self,words:list[str]):

        root = self.TrieNode()

        for word in words:
            node = root
            for char in word:
                if char not in node.children:
                    node.children[char] = self.TrieNode()
                node = node.children[char]
            node.word = word
        return root
        