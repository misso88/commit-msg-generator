from collections import defaultdict

def analyze_diff(diff_text: str):
    files = defaultdict(lambda: {"added": 0, "removed": 0})
    current_file = None

    for line in diff_text.splitlines():
        if line.startswith("+++ b/"):
            current_file = line[6:]
        elif current_file:
            if line.startswith("+") and not line.startswith("+++"):
                files[current_file]["added"] += 1
            elif line.startswith("-") and not line.startswith("---"):
                files[current_file]["removed"] += 1

    return files
