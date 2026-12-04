import re
import shutil
from collections import Counter
from datetime import datetime
from pathlib import Path

# Email pattern used to identify email addresses in the file.
EMAIL_PATTERN = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)

# Matches words and keeps internal apostrophes or hyphens.
WORD_PATTERN = re.compile(r"[a-zA-Z0-9]+(?:['-][a-zA-Z0-9]+)*")


def clean_and_count_words(text):
    """Remove email IDs, ignore case/punctuation, and return word counts."""
    text_without_emails = EMAIL_PATTERN.sub(" ", text)
    words = [word.lower() for word in WORD_PATTERN.findall(text_without_emails)]
    return Counter(words)


class TextFileAnalyzer:
    def __init__(self, filename):
        self.file_path = Path(filename)
        self.content = ""
        self.word_counts = Counter()
        self.emails = []

    def load_file(self):
        """Read the original text file without modifying it."""
        with self.file_path.open("r", encoding="utf-8") as file:
            self.content = file.read()
        self._analyse_content()

    def _analyse_content(self):
        self.word_counts = clean_and_count_words(self.content)
        self.emails = EMAIL_PATTERN.findall(self.content)

    def is_empty(self):
        return len(self.content) == 0

    def display_file(self):
        print("\n----- FILE CONTENTS -----")
        if self.is_empty():
            print("[The file is empty.]")
        else:
            print(self.content, end="" if self.content.endswith("\n") else "\n")

    def create_backup(self, backup_name):
        """Create a backup, refusing to overwrite the source or an existing file."""
        backup_path = Path(backup_name)
        if backup_path.resolve() == self.file_path.resolve():
            raise ValueError("Backup file cannot be the original file.")
        if backup_path.exists():
            raise FileExistsError(f"'{backup_path}' already exists. Choose another name.")
        shutil.copy2(self.file_path, backup_path)
        return backup_path

    def get_statistics(self):
        # splitlines() counts visible text lines and does not add an extra line
        # solely because the file ends with a newline.
        return {
            "lines": len(self.content.splitlines()),
            "words": sum(self.word_counts.values()),
            "characters": len(self.content),
        }

    def get_unique_words(self):
        return sorted(self.word_counts.keys())

    def get_word_frequency(self):
        return dict(self.word_counts)

    def get_top_five(self):
        return self.word_counts.most_common(5)

    def search_word(self, word):
        cleaned = WORD_PATTERN.findall(word.lower())
        if not cleaned:
            return 0
        return self.word_counts.get(cleaned[0], 0)

    def extract_emails(self):
        # Return unique email IDs in the order in which they appear.
        return list(dict.fromkeys(self.emails))

    def create_report_text(self):
        now = datetime.now()
        stats = self.get_statistics()
        lines = [
            "TEXT FILE ANALYZER REPORT",
            "=" * 30,
            f"Source file : {self.file_path}",
            f"Generated   : {now.strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "FILE STATISTICS",
            f"Lines      : {stats['lines']}",
            f"Words      : {stats['words']}",
            f"Characters : {stats['characters']}",
            "",
            "UNIQUE WORDS",
            ", ".join(self.get_unique_words()) or "No words found.",
            "",
            "WORD FREQUENCY",
        ]

        if self.word_counts:
            for word, count in sorted(
                self.word_counts.items(), key=lambda item: (-item[1], item[0])
            ):
                lines.append(f"{word}: {count}")
        else:
            lines.append("No words found.")

        lines.extend(["", "FIVE MOST FREQUENT WORDS"])
        if self.word_counts:
            for word, count in self.get_top_five():
                lines.append(f"{word}: {count}")
        else:
            lines.append("No words found.")

        lines.extend(["", "EMAIL IDS"])
        lines.extend(self.extract_emails() or ["No email IDs found."])
        lines.append("")
        return "\n".join(lines)

    def save_report(self, report_name):
        """Save a timestamped report and never overwrite the source file."""
        report_path = Path(report_name)
        if report_path.resolve() == self.file_path.resolve():
            raise ValueError("Report file cannot be the original file.")
        if report_path.exists():
            raise FileExistsError(f"'{report_path}' already exists. Choose another name.")
        report_path.write_text(self.create_report_text(), encoding="utf-8")
        return report_path
