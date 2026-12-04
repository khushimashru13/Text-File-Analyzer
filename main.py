from analyzer import TextFileAnalyzer


def main():
    print("=" * 32)
    print("       TEXT FILE ANALYZER")
    print("=" * 32)

    filename = input("Enter file name: ").strip()
    analyzer = TextFileAnalyzer(filename)

    try:
        analyzer.load_file()
    except FileNotFoundError:
        print("Error: File not found. Please check the file name.")
        return
    except PermissionError:
        print("Error: You do not have permission to read this file.")
        return
    except OSError as error:
        print(f"Error reading file: {error}")
        return

    if analyzer.is_empty():
        print("Warning: The selected file is empty.")
    else:
        print("File loaded successfully.")

    while True:
        print("\n===== TEXT FILE ANALYZER =====")
        print("1. Display file")
        print("2. Backup file")
        print("3. File statistics")
        print("4. Unique words")
        print("5. Word frequency")
        print("6. Search a word")
        print("7. Extract email IDs")
        print("8. Save report")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                analyzer.display_file()

            elif choice == "2":
                backup_name = input("Enter backup file name: ").strip()
                if not backup_name:
                    print("Backup file name cannot be empty.")
                else:
                    analyzer.create_backup(backup_name)
                    print(f"Backup created successfully: {backup_name}")

            elif choice == "3":
                stats = analyzer.get_statistics()
                print(f"Lines      : {stats['lines']}")
                print(f"Words      : {stats['words']}")
                print(f"Characters : {stats['characters']}")

            elif choice == "4":
                words = analyzer.get_unique_words()
                if words:
                    print(", ".join(words))
                else:
                    print("No words found.")

            elif choice == "5":
                frequencies = analyzer.get_word_frequency()
                if not frequencies:
                    print("No words found.")
                else:
                    print("\nWord frequencies:")
                    for word, count in sorted(
                        frequencies.items(), key=lambda item: (-item[1], item[0])
                    ):
                        print(f"{word}: {count}")

                    print("\nFive most frequent words:")
                    for word, count in analyzer.get_top_five():
                        print(f"{word}: {count}")

            elif choice == "6":
                word = input("Enter word: ").strip()
                if not word:
                    print("Please enter a word to search.")
                else:
                    count = analyzer.search_word(word)
                    print(f"'{word.lower()}' occurs {count} times.")

            elif choice == "7":
                emails = analyzer.extract_emails()
                if emails:
                    print("\n".join(emails))
                else:
                    print("No email IDs found.")

            elif choice == "8":
                report_name = input("Enter report file name (default: report.txt): ").strip()
                if not report_name:
                    report_name = "report.txt"
                saved_path = analyzer.save_report(report_name)
                print(f"Report saved successfully: {saved_path}")

            elif choice == "0":
                print("Thank you for using Text File Analyzer!")
                break

            else:
                print("Invalid choice. Please enter a number from 0 to 8.")

        except FileExistsError as error:
            print(f"Error: {error}")
        except ValueError as error:
            print(f"Error: {error}")
        except OSError as error:
            print(f"File operation failed: {error}")


if __name__ == "__main__":
    main()
