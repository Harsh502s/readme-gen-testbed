# readme-gen-testbed

A tiny Python utility that counts word frequencies from text files or standard input.

## Overview

`wordcount.py` is a small command‑line utility that reads one or more text files and prints the number of lines, words, and characters contained in each file.  

The script parses command‑line arguments using `argparse`, expects at least one file path, and reads each file with an encoding that can be overridden by the environment variable `WORDCOUNT_ENCODING` (defaulting to `utf-8`). For each file it calls a `count` function (presumably defined elsewhere in the module) and outputs a formatted line such as:

```
<filename>: <lines> lines, <words> words, <chars> characters
```

Running the module directly (`python wordcount.py <files>`) executes the `main` function and exits with the returned status code. The project includes a test stub (`tests/test_wordcount.py`) that imports the `count` function for further testing, and a `requirements.txt` that lists `pytest` as a development dependency. An example environment file (`.env.example`) shows how to set `WORDCOUNT_ENCODING`.

## Installation

1. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows use `venv\Scripts\activate`
   ```

2. **Install the required Python packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the environment (optional)**
   - Copy the example environment file and adjust if needed:
     ```bash
     cp .env.example .env
     ```
   - The variable `WORDCOUNT_ENCODING` defined in `.env` (default `utf-8`) is read by `wordcount.py` to determine the file encoding.  

After these steps the project is ready to run the `wordcount` module and its tests.

## Usage

Run the utility with Python, passing one or more text files as arguments:

```bash
python wordcount.py <file1> [<file2> ...]
```

For each supplied file the script prints a line in the form:

```
<file>: <lines> lines, <words> words, <characters> characters
```

The character encoding used when opening the files defaults to `utf-8`.  
You can override it with the `WORDCOUNT_ENCODING` environment variable, e.g.:

```bash
export WORDCOUNT_ENCODING=latin1
python wordcount.py <file>
```

## Configuration

The project reads the following environment variable, as defined in the example environment file `.env.example`:

| Variable | Example Value | Description |
|----------|---------------|-------------|
| `WORDCOUNT_ENCODING` | `utf-8` | Encoding used for word count operations. |

To configure the application, create a `.env` file (or set the variable in your environment) with the desired value for `WORDCOUNT_ENCODING`. No other configuration settings or environment variables are referenced in the provided source.

## Features
- Counts **lines**, **words**, and **characters** in one or more text files.
- Provides a command‑line interface using `argparse` with the description “Count lines, words and characters.”
- Accepts multiple file paths as positional arguments (`files`).
- Prints results in the format: `<path>: <lines> lines, <words> words, <chars> characters`.
- Allows the text encoding to be overridden via the `WORDCOUNT_ENCODING` environment variable (defaults to `utf-8`).
- Returns an exit code of `0` on successful execution.

## Testing

The repository includes a small test suite that uses **pytest**.  
To run the tests:

1. **Install the test dependency**

   ```bash
   pip install -r requirements.txt
   ```

2. **Execute the test suite**

   ```bash
   pytest
   ```

   or equivalently:

   ```bash
   python -m pytest
   ```

The tests are located in `tests/test_wordcount.py` and verify the behavior of the `count` function defined in `wordcount.py`. No additional configuration is required.

## License

MIT License

Copyright (c) 2026 Harsh502s

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files, to deal in the software without restriction, subject to the above copyright notice being included in all copies.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
