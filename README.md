# Huffman-Coding

A Python implementation of the Huffman coding algorithm for lossless text compression. This project includes both theoretical (text-based) and practical (binary) compression modules, along with batch analysis tools and data visualizations.

---

##  Project Presentation

[![Google Slides](https://img.shields.io/badge/Google%20Slides-View%20Presentation-FBBC04?style=for-the-badge&logo=googleslides&logoColor=white)](https://docs.google.com/presentation/d/1twPIlmd2UA56rvQ2BP4i_dhYWefUtmY6kQgTz2rCHig/edit?usp=sharing)

> *Click the badge above to view the full project presentation*

---

##  Features

- **Huffman Tree Construction** — Builds optimal prefix-free codes using min-heap priority queue
- **Text Encoding** — Theoretical compression outputting bit strings for analysis
- **Binary Encoding** — Real compression with byte-level output and padding alignment
- **Batch Processing** — Analyze multiple files across directories automatically
- **Compression Analytics** — Detailed metrics including compression ratio, space saved, and average code length
- **Data Visualization** — matplotlib charts comparing compression performance by file type
- **Lossless Verification** — Encode/decode validation ensures 100% accuracy

---

##  Project Structure

```
huffman-compression/
├── HuffmanTree.py        # Core tree building & code generation
├── HuffmanTextCodec.py   # Text-based encoding/decoding
├── HuffBinaryCodec.py    # Binary encoding/decoding (real compression)
├── HuffmanAnalysis.py    # Batch analysis & visualization
├── ClassTest.py          # Demo and testing
├── TestTextFiles/        # Input files for compression
│   ├── ShortStories/
│   ├── SourceCode/
│   ├── Random/
│   └── Numbers/
├── CodecOutput/          # Text encoding output
└── BinaryOutput/         # Binary encoding output
```

---

##  How It Works

### 1. Frequency Analysis
Characters are counted to build a frequency table:
```python
text = "huffman"
frequencies = freqTable(text)  # {'h': 1, 'u': 1, 'f': 2, 'm': 1, 'a': 1, 'n': 1}
```

### 2. Tree Construction
A min-heap combines the lowest frequency nodes until one tree remains:
```
        (7)
       /   \
     (3)   (4)
     / \   / \
   (1) (2)(2) (2)
    h  ... f  ...
```

### 3. Code Generation
Traverse the tree — left = 0, right = 1 — to assign binary codes:
```
Character | Frequency | Code
------------------------------
    h     |     1     | 000
    u     |     1     | 001
    f     |     2     | 01
    m     |     1     | 100
    a     |     1     | 101
    n     |     1     | 11
```

### 4. Compression Results
| File Type     | Avg Compression | Space Saved |
|---------------|-----------------|-------------|
| Short Stories | ~57%            | ~43%        |
| Source Code   | ~60%            | ~40%        |
| Random Text   | ~75%            | ~25%        |
| Numbers       | ~42%            | ~58%        |

---

##  Getting Started

### Prerequisites
```bash
pip install pandas matplotlib
```

### Quick Start
```python
from HuffmanTextCodec import encode, decode

# Encode a file
tree, codes, original_len, encoded_len, path = encode("input.txt", "output/")

# Decode it back
decoded_text, decoded_path = decode(path, tree, "output/")
```

### Run Full Analysis
```bash
python HuffmanAnalysis.py
```

This will:
- Process all files in `TestTextFiles/`
- Generate compression statistics
- Export results to CSV
- Create visualization charts

---

##  Sample Output

```
============================================================
BINARY ENCODING (Real Compression)
============================================================
   FileType                              File  Original (bytes)  Compressed (bytes)  % compressed  % saved
ShortStories  TheAdventureOfTheVeiledLodger.txt            12841                7282        0.5671   0.4329
  SourceCode                     HuffmanTree.py             1842                1097        0.5955   0.4045
      Random                       random_1.txt              500                 376        0.7520   0.2480
     Numbers                      numbers_1.txt              200                  84        0.4200   0.5800
```

---

##  Technologies Used

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c?style=flat-square&logo=python&logoColor=white)

- **Python** — Core implementation
- **pandas** — Data analysis and CSV export
- **matplotlib** — Compression ratio visualizations
- **heapq** — Min-heap for tree construction
- **collections.Counter** — Frequency table generation

---

##  Algorithm Complexity

| Operation      | Time Complexity | Space Complexity |
|----------------|-----------------|------------------|
| Build Freq Table | O(n)          | O(k)             |
| Build Tree     | O(k log k)      | O(k)             |
| Generate Codes | O(k)            | O(k)             |
| Encode Text    | O(n)            | O(n)             |
| Decode Text    | O(n)            | O(n)             |

*Where n = text length, k = unique characters*

---
