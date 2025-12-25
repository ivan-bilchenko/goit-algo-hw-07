class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root

# Task 1
def find_max(root):
    if root is None:
        return None
    current = root
    while current.right:
        current = current.right
    return current.val

# Task 2
def find_min(root):
    if root is None:
        return None
    current = root
    while current.left:
        current = current.left
    return current.val

# Task 3
def get_sum(root):
    if root is None:
        return 0
    return root.val + get_sum(root.left) + get_sum(root.right)

# Testing the functions
if __name__ == "__main__":
    # Creating the tree
    root = Node(20)
    insert(root, 10)
    insert(root, 30)
    insert(root, 5)  # Minimum
    insert(root, 15)
    insert(root, 25)
    insert(root, 35) # Maximum
    
    # Expected structure:
    #       20
    #      /  \
    #    10    30
    #   /  \   / \
    #  5   15 25  35

    print(f"Maximum value: {find_max(root)}") # Should be 35
    print(f"Minimum value: {find_min(root)}")  # Should be 5
    print(f"Sum of all values: {get_sum(root)}")     # 20+10+30+5+15+25+35 = 140