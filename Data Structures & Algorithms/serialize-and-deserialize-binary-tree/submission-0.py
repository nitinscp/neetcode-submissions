# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if root is None:
            return '#'
        else:
            current_node_str = str(root.val)
            left_node = self.serialize(root.left)
            right_node = self.serialize(root.right)
            return current_node_str + "," + left_node + "," + right_node


        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        print(f" data is {data}")
        sequence = data.split(",")
        print(f" sequence is {sequence}")
        index = 0
        def construct(sequence):
            nonlocal index
            if index >= len(sequence):
                return
            if sequence[index] == '#':
                return None
            else:
                node = TreeNode(int(sequence[index]))
                index +=1
                node.left = construct(sequence)
                index += 1
                node.right = construct(sequence)
                return node
        return construct(sequence)



'''
1 -> 2 -> ""

'''
