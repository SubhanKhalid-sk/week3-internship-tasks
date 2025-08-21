import subprocess
import os
import shutil

if shutil.which("git") is None:
    raise SystemExit("Error: Git is not installed or not in PATH.")

file_name = "your_script.py"

if not os.path.exists(file_name):
    with open(file_name, "w") as f:
        f.write("print('Hello from repo!')\n")

with open(file_name, "a") as f:
    f.write("\nFirst change\n")
subprocess.run(["git", "add", file_name])
subprocess.run(["git", "commit", "-m", "First update"])

with open(file_name, "a") as f:
    f.write("\nSecond change\n")
subprocess.run(["git", "add", file_name])
subprocess.run(["git", "commit", "-m", "Second update"])

subprocess.run(["git", "log", "--oneline"])