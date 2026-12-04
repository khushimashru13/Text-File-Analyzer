# Text File Analyzer

## 1. Introduction
Text File Analyzer is a menu-driven Python application that reads and analyzes text files. It performs different operations such as counting words, finding unique words, calculating word frequency, searching words, extracting email IDs and generating timestamped reports.

## 2. Problem Statement
Develop a menu-driven Python application that reads a text file, creates a backup, analyzes its words, extracts email IDs using regular expressions and saves the results in a report file with the current date and time.

## 3. Objectives
- Read and display the contents of a text file.
- Create a backup of the original file.
- Count lines, words and characters.
- Display unique words in alphabetical order.
- Calculate the frequency of each word.
- Display the five most frequent words.
- Search for a particular word.
- Extract email IDs using regular expressions.
- Generate and save a timestamped report.

## 4. Technologies Used
- **Programming Language:** Python
- **IDE:** Visual Studio Code
- **Modules:** re, datetime, shutil and collections
- **Concepts:** File Handling, OOP, Lists, Dictionaries and Exception Handling.

## 5. Project Structure

```text
Text-File-Analyzer/
│
├── main.py
├── analyzer.py
├── sample.txt
├── backup_sample.txt
├── sample_report.txt
├── README.md
└── Screenshots/
```

## 6. Features
1. Display File – Displays the contents of the selected text file.
2. Backup File – Creates a copy of the original file.
3. File Statistics – Counts lines, words and characters.
4. Unique Words – Displays all unique words alphabetically.
5. Word Frequency – Shows the frequency of each word and the top five frequent words.
6. Search a Word – Searches for a word and displays its occurrence count.
7. Extract Email IDs – Finds email addresses using regular expressions.
8. Save Report – Generates a report containing analysis results and the current date and time.

## 7. Rules for Counting
- Uppercase and lowercase words are treated as the same.
- Punctuation around words is ignored.
- Email IDs are removed before counting words.
- Character count includes spaces and newline characters.
- The original input file is never overwritten.

## 8. How to Run the Project
1. Download or clone the GitHub repository.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run the following command:

```bash
python main.py
```

5. Enter the input file name, for example:

```text
sample.txt
```

6. Select an option from the menu.
7. Enter 0 to exit the application.

## 9. Exception Handling
The application handles:
- Missing file errors.
- Empty text files.
- Invalid menu choices.
- Backup file already existing.
- Invalid file operations.

## 10. Testing
The application is tested with:
- A normal text file.
- An empty text file.
- An incorrect file name.
- Different menu choices.
- Word searching and email extraction.

## 11. Screenshots
Screenshots of the program execution and output are included in the `Screenshots` folder.

## 12. Conclusion
The Text File Analyzer mini project successfully analyzes text files and performs various text-processing operations. It demonstrates the practical use of Python concepts such as file handling, classes, functions, lists, dictionaries, regular expressions and exception handling.

This project helps in understanding how Python can be used to process, analyze and manage text files efficiently.

## 13. Author
**Name: Khushi

**Project:** Text File Analyzer

**Language:** Python
