import os, sys, subprocess

venv = "myenv"
py = os.path.join(venv, "Scripts", "python.exe") if os.name == "nt" else os.path.join(venv, "bin", "python")
if not os.path.exists(py):
    print("missing_venv"); raise SystemExit(1)

print("inside:")
subprocess.run([py, "-m", "pip", "list"])

print("outside:")
subprocess.run([sys.executable, "-m", "pip", "list"])