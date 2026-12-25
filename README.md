<div align="center">

# 🔎 Word Scope

**Analyses text files: line and word counts, a top-words bar chart, and the vocabulary two files share.**

<a href="https://github.com/fifthdivisionghost/word-scope/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/word-scope/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-38bdf8?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-38bdf8?style=flat-square">

<img src="assets/demo.svg" alt="Word Scope running in a terminal">

</div>

## ✨ Features

- Line, word and unique-word counts, plus the longest word
- Top words drawn as a text bar chart, with filler words skipped
- Compares the vocabulary of two files using set operations

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/word-scope.git
cd word-scope
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`File reading` · `String methods` · `Dictionaries` · `Set operations` · `Keyword-only arguments`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`main.py`](main.py) | Menus, prompts and printing |
| [`sample.txt`](sample.txt) | Text to try it on |
| [`test_wordscope.py`](test_wordscope.py) | Unit tests |
| [`wordscope.py`](wordscope.py) | The logic, with no input or printing |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
