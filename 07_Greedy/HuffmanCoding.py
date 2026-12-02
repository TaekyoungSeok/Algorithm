import heapq

class HuffmanNode:
    def __init__(self, char, left = None, right = None):
        self.char = char
        self.left = left
        self.right = right

def buildHuffmanTree(text):
    frequency = {}

    for char in text:
        frequency[char] = frequency.get(char, 0) + 1

    heap = []
    order = 0

    for char, count in frequency.items():
        heapq.heappush(heap, (count, order, HuffmanNode(char)))
        order += 1

    if not heap:
        return None

    while len(heap) > 1:
        count1, _, left = heapq.heappop(heap)
        count2, _, right = heapq.heappop(heap)

        parent = HuffmanNode(None, left, right)
        heapq.heappush(heap, (count1 + count2, order, parent))
        order += 1

    return heap[0][2]

def buildCodes(node, code, codes):
    if node is None:
        return

    if node.char is not None:
        codes[node.char] = code or "0"
        return

    buildCodes(node.left, code + "0", codes)
    buildCodes(node.right, code + "1", codes)

def encode(text, codes):
    return "".join(codes[char] for char in text)

def decode(bits, root):
    if root is None:
        return ""

    if root.char is not None:
        return root.char * len(bits)

    result = []
    node = root

    for bit in bits:
        if bit == "0":
            node = node.left

        else:
            node = node.right

        if node.char is not None:
            result.append(node.char)
            node = root

    return "".join(result)

if __name__ == "__main__":
    text = "aaabaacdd"
    root = buildHuffmanTree(text)
    codes = {}

    buildCodes(root, "", codes)
    bits = encode(text, codes)

    print("코드표:", codes)
    print("인코딩:", bits)
    print("비트 수:", len(bits))
    print("디코딩:", decode(bits, root))