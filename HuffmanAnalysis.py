import os
import pandas as pd
import matplotlib.pyplot as plt
from HuffmanTree import freqTable, buildTree, getCodes
from HuffmanTextCodec import encode, decode
from HuffBinaryCodec import encode as binaryEncode, decode as binaryDecode


def analyzeAllText(testFolder):
    results = []

    for folder in os.listdir(testFolder):
        folderPath = os.path.join(testFolder, folder)

        if not os.path.isdir(folderPath):
            continue

        for filename in os.listdir(folderPath):
            filepath = os.path.join(folderPath, filename)

            try:
                huffTree, codeDict, ogLen, encodedLen, encodedPath = encode(filepath, "CodecOutput")

                uniqueChars = len(codeDict)
                avgHuffcodeLen = encodedLen / ogLen

                results.append({
                    'FileType': folder,
                    'File': filename,
                    'Original (chars)': ogLen,
                    'Original (bits)': ogLen * 8,
                    'Encoded (bits)': encodedLen,
                    'Unique Chars': uniqueChars,
                    'Avg H-code Len': round(avgHuffcodeLen, 3),
                    '% compressed': round(encodedLen / (ogLen * 8), 4),
                    '% saved': round(1 - (encodedLen / (ogLen * 8)), 4)
                })
            except Exception as e:
                print(f"Error processing {filepath}: {e}")

    return pd.DataFrame(results)


def analyzeAllBinary(testFolder):
    results = []

    for folder in os.listdir(testFolder):
        folderPath = os.path.join(testFolder, folder)

        if not os.path.isdir(folderPath):
            continue

        for filename in os.listdir(folderPath):
            filepath = os.path.join(folderPath, filename)

            try:
                huffTree, codeDict, ogLen, compressedBytes, encodedPath = binaryEncode(filepath, "BinaryOutput")

                # Also decode to verify
                decoded, decodedPath = binaryDecode(encodedPath, huffTree, "BinaryOutput")

                uniqueChars = len(codeDict)
                avgHuffcodeLen = (compressedBytes * 8) / ogLen

                results.append({
                    'FileType': folder,
                    'File': filename,
                    'Original (bytes)': ogLen,
                    'Compressed (bytes)': compressedBytes,
                    'Unique Chars': uniqueChars,
                    'Avg H-code Len': round(avgHuffcodeLen, 3),
                    '% compressed': round(compressedBytes / ogLen, 4),
                    '% saved': round(1 - (compressedBytes / ogLen), 4)
                })
            except Exception as e:
                print(f"Error processing {filepath}: {e}")

    return pd.DataFrame(results)


#create visualizations of data w matplotlib
def create_charts(analyseAll):

    # bar chart : map color to file type
    plt.figure(figsize=(12, 6))
    # setting colors to match excel chart
    colors = analyseAll['FileType'].map({
        'ShortStories': '#BA2653',
        'SourceCode': '#EB99B3',
        'Random': '#C8D29D',
        'Numbers': '#8A9B46',
        'DemoFile': '#5588CC'
    })
    plt.barh(analyseAll['File'], analyseAll['% compressed'], color=colors)
    plt.xlabel('% of Original Size After Compression')
    plt.title('Huffman Compression % by File')
    plt.tight_layout()
    plt.savefig('CodecOutput/compressionByFile.png')
    plt.show()

    # Average by file type chart
    plt.figure(figsize=(8, 5))
    fileTypeAvg = analyseAll.groupby('FileType')['% compressed'].mean()

    # Colors in alphabetical order (how groupby sorts)
    fileTypeColors = ['#8A9B46', '#C8D29D', '#BA2653', '#EB99B3']  # Numbers, Random, ShortStories, SourceCode

    fileTypeAvg.plot(kind='bar', color=fileTypeColors)
    plt.ylabel('% File Size Post Encoding ')
    plt.title('Average Compression by File Type')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('CodecOutput/compressionByFiletype.png')
    plt.show()


if __name__ == "__main__":

    # Text-based analysis (theoretical)
    print("=" * 60)
    print("TEXT ENCODING (Theoretical)")
    print("=" * 60)
    textResults = analyzeAllText("TestTextFiles")
    print(textResults.to_string(index=False))
    textResults.to_csv('CodecOutput/textCompressResults.csv', index=False)
    create_charts(textResults)

    # Binary analysis (real compression)
    print("\n" + "=" * 60)
    print("BINARY ENCODING (Real Compression)")
    print("=" * 60)
    binaryResults = analyzeAllBinary("TestTextFiles")
    print(binaryResults.to_string(index=False))
    binaryResults.to_csv('BinaryOutput/binaryCompressResults.csv', index=False)

    # Side-by-side comparison
    comparison = textResults[['FileType', 'File', 'Original (chars)', 'Unique Chars', '% compressed']].copy()
    comparison = comparison.rename(columns={
        'Original (chars)': 'Original Size',
        '% compressed': 'Text %'
    })
    comparison['Binary %'] = binaryResults['% compressed']
    comparison['Binary Bytes'] = binaryResults['Compressed (bytes)']
    comparison['Diff'] = round(comparison['Binary %'] - comparison['Text %'], 4)

    print("\n" + "=" * 60)
    print("SIDE-BY-SIDE COMPARISON")
    print("=" * 60)
    print(comparison.to_string(index=False))
    comparison.to_csv('CodecOutput/compressComp.csv', index=False)