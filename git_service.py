import subprocess
import os

def get_git_diff(project_path: str) -> str:
    if not os.path.isdir(project_path):
        raise ValueError("유효하지 않은 경로입니다.")

    result = subprocess.run(
        ["git", "diff", "--cached", "--no-color"],
        cwd=project_path,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace"
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    return result.stdout
