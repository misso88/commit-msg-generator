import tkinter as tk
from tkinter import messagebox
from git_service import get_git_diff
from generator import generate_commit_message

def on_generate():
    path = path_entry.get().strip()

    try:
        diff = get_git_diff(path)

        if not diff.strip():
            output.delete("1.0", tk.END)
            output.insert(tk.END, "❗ staged 된 변경사항이 없습니다.")
            return

        commit_message = generate_commit_message(diff)

        output.delete("1.0", tk.END)
        output.insert(tk.END, commit_message)

    except Exception as e:
        messagebox.showerror("Error", str(e))

root = tk.Tk()
root.title("Commit Message Generator")
root.geometry("700x400")

tk.Label(root, text="프로젝트 경로").pack(anchor="w", padx=10, pady=5)

path_entry = tk.Entry(root, width=90)
path_entry.pack(padx=10)

tk.Button(root, text="커밋 메시지 생성", command=on_generate).pack(pady=10)

output = tk.Text(root, height=10, wrap="word")
output.pack(padx=10, pady=10, fill="both", expand=True)

root.mainloop()
