#!/usr/bin/env python3
"""Keep each single skill in step with its guide.

Each guide lives in skills/engineering-course-design/references/. The same
text must also be the end of one single skill's SKILL.md, after that skill's
front part. The front part is everything above the second top-level heading.

    python scripts/sync_guides.py check    report problems and change nothing
    python scripts/sync_guides.py sync     rebuild the six single skills, then check

Edit a guide only in references/, then run "sync".
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
FULL_COURSE = "engineering-course-design"
REFERENCES = SKILLS / FULL_COURSE / "references"

# Single skill folder -> its guide in references/.
GUIDES = {
    "learning-objectives-design": "Learning_Objectives_guide.md",
    "prior-knowledge-design": "Prior_Knowledge_guide.md",
    "assessments-design": "Assessments_guide.md",
    "rubrics-and-feedback-design": "Rubrics_n_Feedback_guide.md",
    "active-learning-design": "Active_Learning_guide.md",
    "lesson-plan-design": "Lesson_Planning_guide.md",
}

MAX_LINES = 500         # every SKILL.md stays under this many lines
MAX_DESCRIPTION = 1024  # limit of the Agent Skills format, in characters


def rel(path):
    return path.relative_to(ROOT).as_posix()


def heading_offsets(data):
    """Byte offsets of top-level headings ("# ...") outside code fences."""
    offsets, position, in_fence = [], 0, False
    for line in data.splitlines(keepends=True):
        if line.lstrip().startswith((b"```", b"~~~")):
            in_fence = not in_fence
        elif not in_fence and line.startswith(b"# "):
            offsets.append(position)
        position += len(line)
    return offsets


def split_skill(data):
    """Return (front part, guide text), or None unless there are exactly two headings."""
    offsets = heading_offsets(data)
    if len(offsets) != 2:
        return None
    return data[:offsets[1]], data[offsets[1]:]


def text_problems(path, data):
    problems = []
    if data.startswith(b"\xef\xbb\xbf"):
        problems.append(f"{rel(path)}: starts with a byte-order mark")
    if b"\r" in data:
        problems.append(f"{rel(path)}: has Windows line endings; use plain line endings")
    return problems


def skill_problems(name):
    path = SKILLS / name / "SKILL.md"
    if not path.is_file():
        return [f"{rel(path)}: file is missing"]
    data = path.read_bytes()
    problems = text_problems(path, data)
    lines = data.decode("utf-8").split("\n")
    line_count = len(lines) - 1 if data.endswith(b"\n") else len(lines)
    if line_count >= MAX_LINES:
        problems.append(f"{rel(path)}: {line_count} lines; keep it under {MAX_LINES}")
    fields = {}
    if lines[0] == "---" and "---" in lines[1:]:
        for line in lines[1:lines.index("---", 1)]:
            key, colon, value = line.partition(":")
            if colon and key.strip() == key and key:
                fields[key] = value.strip()
    if sorted(fields) != ["description", "name"]:
        problems.append(f"{rel(path)}: the top must hold exactly two fields, name and description")
        return problems
    if fields["name"] != name:
        problems.append(f"{rel(path)}: name is {fields['name']!r}; it must match the folder {name!r}")
    if len(fields["description"]) > MAX_DESCRIPTION:
        problems.append(f"{rel(path)}: description has {len(fields['description'])} characters; the limit is {MAX_DESCRIPTION}")
    return problems


def pair_problems(name, guide_name):
    """Problems in one single skill and its guide. Called after skill_problems."""
    skill_path = SKILLS / name / "SKILL.md"
    guide_path = REFERENCES / guide_name
    if not guide_path.is_file():
        return [f"{rel(guide_path)}: file is missing"]
    guide = guide_path.read_bytes()
    problems = text_problems(guide_path, guide)
    if b"\\" in guide:
        problems.append(f"{rel(guide_path)}: contains a backslash; write paths with forward slashes")
    if heading_offsets(guide) != [0]:
        problems.append(f"{rel(guide_path)}: must start with its one top-level heading and have no other")
    if not skill_path.is_file():
        return problems
    parts = split_skill(skill_path.read_bytes())
    if parts is None:
        problems.append(f"{rel(skill_path)}: must have exactly two top-level headings, its own title and the guide's")
        return problems
    front, tail = parts
    if any(byte > 127 for byte in front) or b"\\" in front:
        problems.append(f"{rel(skill_path)}: the front part must be plain ASCII with no backslash")
    if tail != guide:
        tail_lines, guide_lines = tail.split(b"\n"), guide.split(b"\n")
        first = next((i for i, (a, b) in enumerate(zip(tail_lines, guide_lines)) if a != b),
                     min(len(tail_lines), len(guide_lines)))
        problems.append(f"{rel(skill_path)}: differs from {rel(guide_path)}, first at line {first + 1} of the guide; run sync")
    return problems


def check():
    problems = skill_problems(FULL_COURSE)
    for name, guide_name in GUIDES.items():
        problems += skill_problems(name)
        problems += pair_problems(name, guide_name)
    for problem in problems:
        print("PROBLEM  " + problem)
    if problems:
        print(f"{len(problems)} problem(s) found.")
        return 1
    print(f"All checks passed: {len(GUIDES) + 1} skills, {len(GUIDES)} guides.")
    return 0


def sync():
    for name, guide_name in GUIDES.items():
        skill_path = SKILLS / name / "SKILL.md"
        guide_path = REFERENCES / guide_name
        if not (skill_path.is_file() and guide_path.is_file()):
            continue  # check() reports the missing file
        guide = guide_path.read_bytes()
        parts = split_skill(skill_path.read_bytes())
        if parts is None or heading_offsets(guide) != [0]:
            print(f"skipped    {rel(skill_path)}  (see the problem below)")
            continue
        front, tail = parts
        if tail == guide:
            print(f"unchanged  {rel(skill_path)}")
        else:
            skill_path.write_bytes(front + guide)
            print(f"rebuilt    {rel(skill_path)}")
    return check()


def main(arguments):
    command = arguments[0] if arguments else "check"
    if command not in ("check", "sync") or len(arguments) > 1:
        print(__doc__)
        return 2
    return check() if command == "check" else sync()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
