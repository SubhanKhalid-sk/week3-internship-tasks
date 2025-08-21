import subprocess
subprocess.run(["python", "-m", "venv", "venv"])
subprocess.run([r"venv\Scripts\pip", "install", "-r", "requirements.txt"])