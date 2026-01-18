import os
from HuffmanTree import freqTable, buildTree, getCodes


def encode(inputFile, outputFolder):
    # Get file name
    fileName = os.path.basename(inputFile)
    fileName = os.path.splitext(fileName)[0]
    outputPath = f"{outputFolder}/{fileName}-encoded.bin"

    # Read original text
    with open(inputFile, 'r', encoding='utf-8') as file:
        text = file.read()

    # Build huffman codes
    freqs = freqTable(text)
    huffTree = buildTree(freqs)
    codes = getCodes(huffTree, "", {})

    # Encode text to bit string
    bitString = ""
    for char in text:
        bitString += codes[char]

    # Pad to multiple of 8
    padding = 8 - (len(bitString) % 8)
    if padding != 8:
        bitString += '0' * padding
    else:
        padding = 0

    # Convert every 8 bits to a byte
    byteArray = bytearray()
    for i in range(0, len(bitString), 8):
        byte = bitString[i:i+8]
        byteArray.append(int(byte, 2))

    # Write binary file (first byte = padding count)
    with open(outputPath, 'wb') as file:
        file.write(bytes([padding]))
        file.write(byteArray)

    # Return tree, codes, original chars, compressed bytes, path
    return huffTree, codes, len(text), len(byteArray) + 1, outputPath


def decode(encodedFile, huffTree, outputFolder):
    # Get file name
    fileName = os.path.basename(encodedFile)
    fileName = fileName.replace("-encoded.bin", "-decoded.txt")
    outputPath = f"{outputFolder}/{fileName}"

    # Read binary file
    with open(encodedFile, 'rb') as file:
        data = file.read()

    # First byte is padding count
    padding = data[0]
    data = data[1:]

    # Convert bytes back to bit string
    bitString = ""
    for byte in data:
        bitString += format(byte, '08b')

    # Remove padding
    if padding > 0:
        bitString = bitString[:-padding]

    # Traverse tree to decode
    decoded = ""
    node = huffTree
    for bit in bitString:
        if bit == '0':
            node = node.left
        else:
            node = node.right
        if node.left is None and node.right is None:
            decoded += node.char
            node = huffTree

    # Write decoded text
    with open(outputPath, 'w', encoding='utf-8') as file:
        file.write(decoded)

    return decoded, outputPath


if __name__ == "__main__":
    inputFile = "TestTextFiles/ShortStories/TheAdventureOfTheVeiledLodger.txt"
    outputFolder = "BinaryOutput"

    # Encode
    huffTree, codes, ogLen, compressedBytes, encodedPath = encode(inputFile, outputFolder)

    print(f"Original: {ogLen} chars ({ogLen} bytes)")
    print(f"Compressed: {compressedBytes} bytes")
    print(f"Ratio: {compressedBytes / ogLen:.2%}")
    print(f"Saved: {(1 - compressedBytes / ogLen):.2%}")
    print(f"Encoded file: {encodedPath}")

    # Decode
    decoded, decodedPath = decode(encodedPath, huffTree, outputFolder)

    # Verify
    with open(inputFile, 'r', encoding='utf-8') as file:
        original = file.read()
    print(f"\nDecoded matches original: {original == decoded}")
    print(f"Decoded file: {decodedPath}")
