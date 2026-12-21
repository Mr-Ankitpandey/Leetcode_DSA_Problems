import re
import subprocess
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from urllib.parse import quote

ROOT = Path(".")
README = ROOT / "README.md"

START = "<!-- SOLUTIONS_START -->"
END = "<!-- SOLUTIONS_END -->"

problems = []

for folder in ROOT.iterdir():

    if not folder.is_dir():
        continue

    match = re.fullmatch(r"(\d+)-(.+)", folder.name)

    if not match:
        continue

    number, slug = match.groups()

    timestamp = subprocess.check_output(
        [
            "git", "log", "-1",
            "--format=%ct", "--", folder.name
        ],
        text=True
    ).strip()

    if not timestamp:
        continue

    date = datetime.fromtimestamp(
        int(timestamp),
        tz=ZoneInfo("Asia/Kolkata")
    )

    title = re.sub(r"-+", " ", slug).title()

    problems.append({
        "number": int(number),
        "title": title,
        "folder": folder.name,
        "date": date
    })

# Most recently updated problems first
problems.sort(
    key=lambda p: (p["date"], p["number"]),
    reverse=True
)

lines = [
    START,
    "",
    "## LeetCode Solutions",
    "",
    f"**Total problems in repository: {len(problems)}**",
    "",
    "Sorted by latest problem submissions.",
    "",
    "| # | Problem | Last Updated | Solution |",
    "|---|---|---|---|"
]

for p in problems:
    date = p["date"].strftime("%d %b %Y")
    link = quote(p["folder"])

    lines.append(
        f"| {p['number']} | {p['title']} "
        f"| {date} | [View Solution](./{link}/) |"
    )

lines.extend(["", END])

new_section = "\n".join(lines)

existing = (
    README.read_text(encoding="utf-8")
    if README.exists()
    else "# LeetCode DSA Problems\n"
)

if START in existing and END in existing:
    before, rest = existing.split(START, 1)
    _, after = rest.split(END, 1)
    updated = before + new_section + after
else:
    updated = existing.rstrip() + "\n\n" + new_section + "\n"

README.write_text(updated, encoding="utf-8")

print(f"README updated with {len(problems)} problems.")
