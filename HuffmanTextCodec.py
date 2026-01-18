import os
from HuffmanTree import Node, freqTable, buildTree, getCodes


def encode(inputFile, outputFolder):

    # get file name so we can name output
    fileName = os.path.basename(inputFile)
    fileName = os.path.splitext(fileName)[0] #remove .txt

    # output file path and name
    outputPath = f"{outputFolder}/{fileName}-encoded.txt"

    #read all text from file
    with open(inputFile, 'r', encoding='utf-8') as ogFile:
        text = ogFile.read() #file as string

    # make freq table from text
    freqs = freqTable(text)
    huffTree = buildTree(freqs) #build huffman tree
    codes = getCodes(huffTree, "", {}) #get code dict

    # Encode text to bit string
    encoded = ""
    for char in text:
        encoded += codes[char]

    # put encoded text in a file
    with open(outputPath, 'w', encoding='utf-8') as file:
        file.write(encoded)

    #return the root, code dict, len text before and after, then output path
    return huffTree, codes, len(text), len(encoded), outputPath


def decode(encodedFile, huffTree, outputFolder):

    # Get encoded file name, replace encoded with decoded
    fileName = os.path.basename(encodedFile)
    fileName = fileName.replace("-encoded", "-decoded")

    outputPath = f"{outputFolder}/{fileName}"

    # Read encoded file get string of bits
    with open(encodedFile, 'r', encoding='utf-8') as file:
        textBits = file.read()

    # traverse tree following the bits path till a leaf and add that
    decoded = ""
    node = huffTree

    for bit in textBits:
        if bit == '0':
            node = node.left
        else:
            node = node.right
        #when at leaf (single char) add that char to the decoded file
        if (node.left is None ) and (node.right is None) :
            decoded += node.char
            node = huffTree

    # make a file for the decoded string
    with open(outputPath, 'w', encoding='utf-8') as outputFile:
        outputFile.write(decoded)

    return decoded, outputPath


if __name__ == "__main__":

    #test file
    inputFile = "TestTextFiles/ShortStories/TheAdventureOfTheVeiledLodger.txt"
    outputFolder = "CodecOutput"

    huffTree, codeDict, ogLen, encodedLen, encodedPath = encode(inputFile, outputFolder)

    #console test od encode funct
    print(f"Original Length: {ogLen} chars = ({ogLen * 8} bits)")
    print(f"Encoded Length: {encodedLen} bits")

    # length of encoded file(all bits) / the bit amount of the original file (og len*8) and make it a percent
    print(f"{(encodedLen / (ogLen * 8)) * 100:.2f}%")
    #print(f"Encoded file: {encodedPath}")

    #decode the encoded test file
    decoded, decodedPath = decode(encodedPath, huffTree, outputFolder)

    #read the original file into a string and compare it to the decoded file
    #comparing not just len checks it decoded correctly
    with open(inputFile, 'r', encoding='utf-8') as file:
        original = file.read()
    print(f"Decoded matches original: {original == decoded}")

    #print(f"Decoded file: {decodedPath}")