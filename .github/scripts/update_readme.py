from __future__ import annotations

import random
import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

README_PATH = Path("README.md")
START_MARKER = "<!-- AUTO-UPDATE:START -->"
END_MARKER = "<!-- AUTO-UPDATE:END -->"

DAYS_ID = [
    "Senin",
    "Selasa",
    "Rabu",
    "Kamis",
    "Jumat",
    "Sabtu",
    "Minggu",
]

MONTHS_ID = [
    "",
    "Januari",
    "Februari",
    "Maret",
    "April",
    "Mei",
    "Juni",
    "Juli",
    "Agustus",
    "September",
    "Oktober",
    "November",
    "Desember",
]

QUOTES = [
    ("First, solve the problem. Then, write the code.", "John Johnson"),
    ("Simplicity is prerequisite for reliability.", "Edsger W. Dijkstra"),
    ("Make it work, make it right, make it fast.", "Kent Beck"),
    ("Programs must be written for people to read, and only incidentally for machines to execute.", "Harold Abelson"),
    ("Premature optimization is the root of all evil.", "Donald Knuth"),
    ("Any fool can write code that a computer can understand. Good programmers write code that humans can understand.", "Martin Fowler"),
    ("Talk is cheap. Show me the code.", "Linus Torvalds"),
    ("Clean code always looks like it was written by someone who cares.", "Robert C. Martin"),
    ("The best error message is the one that never shows up.", "Thomas Fuchs"),
    ("Code is like humor. When you have to explain it, it’s bad.", "Cory House"),
    ("Before software can be reusable it first has to be usable.", "Ralph Johnson"),
    ("Measuring programming progress by lines of code is like measuring aircraft building progress by weight.", "Bill Gates"),
    ("Debugging is twice as hard as writing the code in the first place.", "Brian Kernighan"),
    ("Perfection is achieved not when there is nothing more to add, but rather when there is nothing more to take away.", "Antoine de Saint-Exupery"),
    ("Walking on water and developing software from a specification are easy if both are frozen.", "Edward V. Berard"),
    ("Good software, like wine, takes time.", "Joel Spolsky"),
    ("Deleted code is debugged code.", "Jeff Sickel"),
    ("It’s not a bug; it’s an undocumented feature.", "Anonymous"),
    ("Software and cathedrals are much the same — first we build them, then we pray.", "Sam Redwine"),
    ("Testing leads to failure, and failure leads to understanding.", "Burt Rutan"),
    ("A good programmer is someone who always looks both ways before crossing a one-way street.", "Doug Linder"),
    ("The most disastrous thing that you can ever learn is your first programming language.", "Alan Kay"),
    ("Controlling complexity is the essence of computer programming.", "Brian Kernighan"),
    ("Optimism is an occupational hazard of programming: feedback is the treatment.", "Kent Beck"),
    ("There are only two kinds of languages: the ones people complain about and the ones nobody uses.", "Bjarne Stroustrup"),
    ("In theory, theory and practice are the same. In practice, they’re not.", "Yogi Berra"),
    ("Fix the cause, not the symptom.", "Steve Maguire"),
    ("Every great developer you know got there by solving problems they were unqualified to solve until they actually did it.", "Patrick McKenzie"),
    ("Quality is not an act, it is a habit.", "Aristotle"),
    ("Small daily improvements over time lead to stunning results.", "Robin Sharma"),
]


def format_indonesian_datetime(tz_name: str, label: str) -> str:
    now = datetime.now(ZoneInfo(tz_name))
    day_name = DAYS_ID[now.weekday()]
    month_name = MONTHS_ID[now.month]
    return f"{day_name}, {now.day} {month_name} {now.year} {now:%H:%M:%S} {label}"


def build_section() -> str:
    wib = format_indonesian_datetime("Asia/Jakarta", "WIB")
    wita = format_indonesian_datetime("Asia/Makassar", "WITA")
    wit = format_indonesian_datetime("Asia/Jayapura", "WIT")
    quote, author = random.choice(QUOTES)

    return (
        f"{START_MARKER}\n"
        f"**⏰ Diperbarui pada:**\n"
        f"- **WIB:** {wib}\n"
        f"- **WITA:** {wita}\n"
        f"- **WIT:** {wit}\n\n"
        f"**💡 Kutipan Inspiratif:**\n"
        f'> *"{quote}"* — {author}\n\n'
        f"🤝 **Jangan lupa follow:** [Instagram @tams_kaisar](https://instagram.com/tams_kaisar) • [GitHub @codewithtama](https://github.com/codewithtama)\n"
        f"{END_MARKER}"
    )


def main() -> None:
    content = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        re.DOTALL,
    )
    if not pattern.search(content):
        raise SystemExit(
            f"Markers {START_MARKER} and {END_MARKER} not found in {README_PATH}"
        )

    updated = pattern.sub(build_section(), content, count=1)
    README_PATH.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
