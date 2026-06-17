class Solution:
    def partition(self, s: str) -> List[List[str]]:
        total_partition = []

        def is_palindrome(substr):
            print(f"substring is {substr}")
            if substr == substr[::-1]:
                return True
            return False            

        def backtrack(start_index,partition):
            if start_index >= len(s):
                total_partition.append(partition[:])
                return
            
            for index in range(start_index, len(s)):
                prefix = s[start_index:index+1]
                if is_palindrome(prefix):
                    partition.append(prefix)
                    backtrack(index+1,partition)
                    partition.pop()
        backtrack(0,[])
        return total_partition
            
        
        