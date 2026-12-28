#!/usr/bin/env python3
"""Look for instructor-only material in the public repo. Run before every commit:
       git add ...  then  python 09_tools/check_public.py
Checks every tracked or staged file two ways:
  1. its path (solution, key, quiz, exam, GR1, Q02, ...)
  2. the text inside Word, PowerPoint, Excel, notebook and text files (e.g. "ANSWER KEY")
It can't read PDFs, images or .mlx files, and it can't recognize a solution that
isn't labeled as one, so still review what you commit."""
import re, subprocess, sys, zipfile

# Whole words only, so "examples" and "keyboard" pass. Edit for this course.
NAME = re.compile(r"(?<![a-z])(solutions?|soln?s?|answers?|keys?|rubrics?|quiz(zes)?|exams?"
                  r"|midterms?|finals?(?![ _-]?projects?)|instructors?|gr[ _-]?\d+|q\d{1,2})(?![a-z0-9])", re.I)
TEXT = re.compile(r"answer key|instructor[- ]only|solution key|academic testing material"
                  r"|not be released from academic security", re.I)
# Files that are allowed to match, by exact path (each one reviewed by the instructor).
ALLOW = {"CLAUDE.md", "README.md", "09_tools/README.md", "09_tools/check_public.py"}

def words(path):
    """Split camelCase so Lab3Solution.pdf is caught like Lab3_Solution.pdf."""
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z][a-z])", "_", path)

def text_of(path):
    """Text of a file, including slide notes and comments; '' if it can't be read as text."""
    if path.lower().endswith((".docx", ".pptx", ".xlsx")):
        with zipfile.ZipFile(path) as z:
            xml = [z.read(n).decode("utf8", "ignore") for n in z.namelist() if n.endswith(".xml")]
        # Paragraph ends become spaces, then all tags go, so split-up words rejoin.
        return " ".join(re.sub(r"<[^>]+>", "", re.sub(r"</[aw]:p>", " ", x)) for x in xml)
    if path.lower().endswith((".md", ".txt", ".m", ".py", ".ipynb", ".html", ".csv", ".tex", ".cpp", ".h")):
        return open(path, encoding="utf8", errors="ignore").read()
    return ""

root = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True, encoding="utf8").strip()
files = subprocess.check_output(["git", "-C", root, "ls-files", "-z"], text=True, encoding="utf8").split("\0")
problems = []
for f in filter(None, files):
    if f in ALLOW:
        continue
    if NAME.search(words(f)):
        problems.append(f"name:     {f}")
    try:
        hit = TEXT.search(text_of(f"{root}/{f}"))
        if hit:
            problems.append(f'contents: {f}  ("{hit.group(0)}")')
    except FileNotFoundError:
        pass                      # deleted from the folder but not yet from git
    except (OSError, zipfile.BadZipFile) as err:
        problems.append(f"unread:   {f}  ({err})")
print("\n".join(problems) or "check_public: nothing found.")
sys.exit(1 if problems else 0)
