# wc-tool

A tiny, dependency-free command-line utility that counts the number of **lines**,
**words**, and **characters** in a text file (or from standard input).

## Features

- Pure Python 3 standard library — no third-party dependencies.
- Reads from a file or from standard input (`-`).
- Simple, predictable output.

## Installation

No installation is required beyond Python 3.7+. Clone the repository and run it:

```bash
git clone https://github.com/your-username/my-open-source-project.git
cd my-open-source-project
```

## Usage

Run against a file:

```bash
python main.py README.md
```

Read from standard input:

```bash
cat README.md | python main.py -
```

## Example

```text
$ python main.py README.md
lines: 42
words: 180
chars: 1024
```

## License

This project is licensed under the terms of the [MIT License](LICENSE).
