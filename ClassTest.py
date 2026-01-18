from HuffmanAnalysis import analyzeAllText, analyzeAllBinary
from HuffmanTree import *

if __name__ == "__main__":

    # Text encoding
    print("=" * 60)
    print("TEXT ENCODING RESULTS")
    print("=" * 60)
    results = analyzeAllText("ClassEx")
    print(results.to_string(index=False))

    #Huff tree
    print("\n" + "=" * 60)
    print("HUFFMAN TREE DEMO")
    print("=" * 60)

    demo_path = "ClassEx/DemoFile/DemoFile.txt"

    with open(demo_path, "r", encoding="utf-8") as f:
        text = f.read()

    #freq table , tree, code dict
    frequencies = freqTable(text)
    tree = buildTree(frequencies)
    codes = getCodes(tree, "", {})

    print(f"\nOriginal text: {repr(text)}")
    print(f"\nFrequencies: {frequencies}")
    print(f"\nCodes: {codes}\n")

    print("Character | Frequency | Code")
    print("-" * 30)
    for char, freq in frequencies.items():
        display = repr(char) if char == ' ' else char
        print(f"    {display}     |     {freq}     | {codes[char]}")

    print("\nTree:")
    printTree(tree)

    #  Binary compression results
    print("\n" + "=" * 60)
    print("BINARY ENCODING RESULTS")
    print("=" * 60)
    binaryResults = analyzeAllBinary("ClassEx")
    print(binaryResults.to_string(index=False))
