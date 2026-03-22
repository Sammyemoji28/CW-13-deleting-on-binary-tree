
class Node():
    def __init__(self, val):
        self.value = val
        self.leftC = None
        self.rightC = None
        self.leftC_Max = None
        self.rightC_Max = None
    def insert(self, root, val):
        if root == None:
            return Node(val)
        if val < root.value:
            root.leftC = self.insert(root.leftC, val)
        else:
            root.rightC = self.insert(root.rightC, val)
        return root
    
    def inorder(self, node):
        if node:
            self.inorder(node.leftC)
            print(f"This root value is {node.value}")
            self.inorder(node.rightC)

    def findMax(self, node):
        if node:
            leftMax = self.findMax(node.leftC)
            rightMax = self.findMax(node.rightC)
            finalVal = max(node.value, leftMax, rightMax)
            
            return finalVal
        else:
            return -1
    
    def findMin(self, node):
        while node.leftC:
            node = node.leftC
        return node
    
    def deleteNode(self, root, value):
        if not root:
            return root
        if root:
            if value < root.value:
                root.leftC = self.deleteNode(root.leftC, value)
            elif value > root.value:
                root.rightC = self.deleteNode(root.rightC, value)
            else:
                # - first case : no children
                if not root.leftC and not root.rightC:
                    return None
                # - second case : one child
                if not root.leftC:
                    return root.rightC
                if not root.rightC:
                    return root.leftC
                # - third case : both children
                # - finding the minimum (smaller) value
                temp = self.findMin(root.rightC)
                root.value = temp.value
                root.rightC = self.deleteNode(root.rightC, temp.value)
        return root

        
root = Node(100)
root.insert(root, 75)
root.insert(root, 80)
root.insert(root, 90)
root.insert(root, 88)
root.insert(root, 65)
root.insert(root, 78)
root.inorder(root)
maxVal = root.findMax(root)
print(f"The highest value in this tree is {maxVal}!")
root.deleteNode(root, 80)
root.inorder(root)