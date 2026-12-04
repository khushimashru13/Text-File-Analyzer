# Text File Analyzer

A menu-driven Python mini project that displays a text file, creates a backup,
counts lines/words/characters, lists unique words, calculates word frequency,
searches for a word, extracts email IDs, and saves a timestamped report.

## Files
- `main.py` – menu and user interaction
- `analyzer.py` – class and text-processing functions (user-defined module)
- `sample.txt` – sample input file
- `backup_sample.txt` – sample backup
- `sample_report.txt` – example generated report

## Requirements
- Python 3.x
- No external packages required

## Run
1. Keep `main.py`, `analyzer.py`, and your text file in the same folder.
2. Open a terminal in this folder.
3. Run:

   ```bash
   python main.py
   ```

4. Enter `sample.txt` when asked for the input file name.
5. Select options 1–8 from the menu. Choose 0 to exit.

## Counting rules
- Words are counted without case sensitivity.
- Punctuation around words is ignored.
- Email addresses are removed before word counting.
- Character count includes spaces and newline characters.
- The original input file is never overwritten. Backup and report creation
  refuse to overwrite an existing file.

## Test cases
- Normal file: use `sample.txt`.
- Empty file: create an empty file and enter its name.
- Missing file: enter a file name that does not exist.
- Invalid menu choice: enter a number outside 0–8.
