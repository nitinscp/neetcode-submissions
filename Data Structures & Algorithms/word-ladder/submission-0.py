class Solution:
    def ladderLength(self, begin_word: str, end_word: str, wordList: List[str]) -> int:
        if begin_word== end_word :
            return 0
        word_set = set(wordList)
        if end_word not in word_set:
            return 0
	
        queue = deque()
        min_words_length = 0
        queue.append(begin_word)
        visited = set()
        visited.add(begin_word)
        
        while queue:
            queue_length = len(queue)
            for _ in range(queue_length):
                current_word = queue.popleft()
                if current_word == end_word:
                    return min_words_length + 1
                for index in range(len(current_word)):
                    for new_char in "abcdefghijklmnopqrstuvwxyz":
                        next_word = current_word[:index]+new_char + current_word[index+1:]
                        if next_word in word_set and next_word not in visited:
                            queue.append(next_word)
                            visited.add(next_word)
            min_words_length += 1
        return 0

        