import os, sys, subprocess

venv = "myenv"
r = subprocess.run([sys.executable, "-m", "venv", venv], capture_output=True, text=True)
if r.returncode != 0:
    print("venv_error"); print((r.stderr or "").splitlines()[-1] if r.stderr else ""); raise SystemExit(1)

py = os.path.join(venv, "Scripts", "python.exe") if os.name == "nt" else os.path.join(venv, "bin", "python")
subprocess.run([py, "-m", "pip", "install", "--upgrade", "pip"])
r2 = subprocess.run([py, "-m", "pip", "install", "requests", "pandas"], capture_output=True, text=True)
if r2.returncode != 0:
    print("pip_error"); print((r2.stderr or "").splitlines()[-1] if r2.stderr else ""); raise SystemExit(1)
print("done")