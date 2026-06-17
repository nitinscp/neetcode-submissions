class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        #BFS as min transformation is asked in the question

        words_set = set(wordList)

        visited = set()

        queue = deque([(beginWord,0)])
        visited.add(beginWord)

        transformation_count = 0

        while queue:
            current_word, transformation = queue.popleft()
            print(f" currnet_word {current_word}")

            if current_word == endWord:
                return transformation + 1
            
            #transformation_count += 1
            for index in range(len(current_word)):

                for char in "abcdefghijklmnopqrstuvwxyz":

                    if current_word[index] == char:
                        continue
                    
                    next_word = current_word[:index] + char + current_word[index+1:]

                    if next_word in words_set and next_word not in visited:
                        print(f"Next word {next_word}")
                        queue.append((next_word,transformation+1))
                        visited.add(next_word)
            
        return 0  



        