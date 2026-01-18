from collections import Counter
from dataclasses import dataclass
import heapq


@dataclass
class Node:
    char: str
    freq: int
    left: 'Node' = None
    right: 'Node' = None

    def __lt__(self, other):
        return self.freq < other.freq

#Make Freq table
def freqTable(text):
    return Counter(text)

#make nodes & Build huffman tree
def buildTree(frequencies):

    #build nodes from vals in freq table
    heap = []
    for char, freq in frequencies.items():
        node = Node(char, freq)
        heap.append(node)

    #makes min heap
    heapq.heapify(heap)

    #while the heap is not just the root element (max freq)
    while len(heap) != 1:

        left = heapq.heappop(heap) #smallest node of heap
        right = heapq.heappop(heap) # next smallest node

        #make parent node char a concat of the children
        parentChar = (left.char or '') + (right.char or '')

        #making the internal node as parent of the two smallest nodes
        # with the combined chars and freq as its val
        parent = Node(parentChar, left.freq + right.freq, left, right)

        #add that new combined node back into the heap
        heapq.heappush(heap, parent)

    #returning the root of the huff tree which is the last node left in the heap
    return heap[0]

# recursivley traverses through a huffman tree
# and obtains code to letter list
def getCodes(node, code, codeList):

    #if node is leaf (single letter) add it to the list
    # & assign the code accumulated so far
    if (node.left is None ) and (node.right is None) :
        codeList[node.char] = code
    else:
    # if left exists +0 to code and recurse,, if right +1
        getCodes(node.left, code + "0", codeList)
        getCodes(node.right, code + "1", codeList)

    return codeList


def findHeight(node):
    if node is None:
        return -1
    return max(findHeight(node.left), findHeight(node.right)) + 1


def fillMatrix(node, row, col, height, matrix):
    if node is None:
        return

    matrix[row][col] = f"{node.char}:{node.freq}"

    offset = 2 ** (height - row - 1)

    if node.left:
        fillMatrix(node.left, row + 1, col - offset, height, matrix)
    if node.right:
        fillMatrix(node.right, row + 1, col + offset, height, matrix)

# Update with pretty printing
def printTree(root):
    height = findHeight(root)
    rows = height + 1
    cols = 2 ** (height + 1) - 1

    matrix = [["" for _ in range(cols)] for _ in range(rows)]

    fillMatrix(root, 0, (cols - 1) // 2, height, matrix)

    for row in matrix:
        print("".join(cell.center(3) if cell else " " * 3 for cell in row))


if __name__ == "__main__":
    text = "huffman"
    frequencies = freqTable(text)
    tree = buildTree(frequencies)
    codes = getCodes(tree, "", {})

    print(f" \n {frequencies} \n \n {codes} \n")

    print("Character | Frequency | Code")
    print("-" * 30)
    for char, freq in frequencies.items():
        display = repr(char) if char == ' ' else char
        print(f"    {display}     |     {freq}     | {codes[char]}")

    print("\nTree:")
    printTree(tree)