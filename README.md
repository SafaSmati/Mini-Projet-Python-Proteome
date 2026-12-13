# English Words in the Human Proteome

## Project Overview

This Python project aims to identify English words appearing in human protein sequences using a dataset of approximately 3,000 common English words and human proteome data.

The application automatically processes biological sequences, searches for English words, counts their occurrences, and displays the results through a graphical user interface.

## Objectives

- Read and process a list of common English words.
- Extract protein sequences from a FASTA file.
- Search for English words within protein sequences.
- Count the number of distinct sequences containing each word.
- Calculate the total number of occurrences of each word.
- Identify the most frequent word according to both counting methods.
- Display the results through a simple graphical interface.

## Project Structure

```text
Mini-Projet-Python-Proteome/
│
├── main.py
├── words_in_proteome.py
├── english-common-words.txt
├── human-proteome.fasta
└── README.md
```

### Files Description

| File | Description |
|---|---|
| `main.py` | Main application and graphical interface built with Tkinter. |
| `words_in_proteome.py` | Functions for reading files, processing sequences, searching words, and calculating statistics. |
| `english-common-words.txt` | List of approximately 3,000 common English words. |
| `human-proteome.fasta` | Human protein sequences in FASTA format. |

## Search Methods

The application implements two complementary search methods:

**1. Distinct Sequence Counting**

Counts the number of different protein sequences containing each English word.

**2. Total Occurrence Counting**

Counts the total number of times each English word appears across all protein sequences.

A reusable function is also implemented to identify the most frequent word and calculate its percentage when required.

## Results

The application processed:

- **2,964** English words.
- **20,588** human protein sequences.

The most frequent word identified by both methods was **ALL**.

| Measurement | Result |
|---|---:|
| Most frequent word | ALL |
| Distinct sequences containing ALL | 6,519 |
| Percentage of sequences | 31.66% |
| Total occurrences of ALL | 9,556 |

These results highlight the difference between counting the number of sequences containing a word and counting all its occurrences.

## Technologies and Concepts

- Python
- Tkinter
- File handling
- Lists and dictionaries
- Loops and conditional statements
- Functions
- String processing
- FASTA file format

## How to Run

1. Clone this repository:

```bash
git clone https://github.com/SafaSmati/Mini-Projet-Python-Proteome.git
```

2. Navigate to the project directory:

```bash
cd Mini-Projet-Python-Proteome
```

3. Run the application:

```bash
python main.py
```

Make sure Python is installed on your computer and that all project files are in the same directory.

## Conclusion

This project demonstrates how Python can be used to automate text searching and data processing on biological datasets.

It provided practical experience in file manipulation, data structures, string processing, reusable functions, and graphical interface development using Tkinter.

The application also illustrates how computational techniques can support the exploration of biological data.

## Author

**Safa Smati**

Business Intelligence Student – ESEN

GitHub: [SafaSmati](https://github.com/SafaSmati)
