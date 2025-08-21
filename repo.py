import subprocess
import os
import shutil

if shutil.which("git") is None:
    raise SystemExit("Error: Git is not installed or not in PATH.")

file_name = "your_script.py"

if not os.path.exists(file_name):
    with open(file_name, "w") as f:
        f.write("print('Hello from repo!')\n")

subprocess.run(["git", "init"])
subprocess.run(["git", "add", file_name])
subprocess.run(["git", "commit", "-m", "Initial commit"])
subprocess.run(["git", "branch", "-M", "main"])
repo_url = "https://github.com/USERNAME/REPO.git"
subprocess.run(["git", "remote", "add", "origin", repo_url])
subprocess.run(["git", "push", "-u", "origin", "main"])