import subprocess
subprocess.run(["python", "-m", "pip", "freeze"], stdout=open("requirements.txt", "w"))