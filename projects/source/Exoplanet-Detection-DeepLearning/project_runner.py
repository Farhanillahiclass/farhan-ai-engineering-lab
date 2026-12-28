from __future__ import annotations
import json, subprocess, sys, venv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE / "project-run.json").read_text(encoding="utf-8"))
ENV = HERE / ".venv"
PY = ENV / "Scripts" / "python.exe"

def setup():
    if not PY.exists():
        print("Creating isolated virtual environment for this project...")
        venv.EnvBuilder(with_pip=True).create(ENV)
    subprocess.run([str(PY), "-m", "pip", "install", "--upgrade", "pip"], check=True)
    req = HERE / "requirements.txt"
    if req.exists():
        subprocess.run([str(PY), "-m", "pip", "install", "-r", str(req)], check=True)
    extras = CFG.get("extras", [])
    if extras:
        subprocess.run([str(PY), "-m", "pip", "install", *extras], check=True)

def execute(args):
    setup()
    subprocess.run([str(PY), *args], cwd=HERE, check=False)

def main():
    action = sys.argv[1] if len(sys.argv) > 1 else "run"
    kind = CFG["kind"]
    if action == "setup":
        setup()
        print("Environment ready.")
        input("Press Enter to close.")
        return
    if action == "test":
        if not CFG.get("tests"):
            print("No automated test suite is configured for this project.")
        else:
            setup()
            subprocess.run([str(PY), "-m", "pip", "install", "pytest"], check=False)
            subprocess.run([str(PY), "-m", "pytest", "-q"], cwd=HERE, check=False)
        input("Press Enter to close.")
        return
    if kind == "notebook":
        target = CFG.get("notebook") or "."
        args = ["-m", "jupyter", "lab"]
        if target != ".": args.append(target)
        execute(args)
    elif kind == "python":
        execute([CFG["entry"]])
    elif kind == "streamlit":
        execute(["-m", "streamlit", "run", CFG["entry"]])
    elif kind == "package_cli":
        setup()
        subprocess.run([str(PY), "-m", "pip", "install", "-e", "."], cwd=HERE, check=False)
        subprocess.run([str(PY), CFG["entry"]], cwd=HERE, check=False)
    elif kind == "chatbot":
        choice = input("1) Streamlit app  2) run.py  3) WhatsApp dashboard.py : ").strip()
        setup()
        cmd = (["-m","streamlit","run","streamlit_app.py"] if choice=="1" else
               ["run.py"] if choice=="2" else
               ["whatsapp_app/dashboard.py"] if choice=="3" else [])
        if cmd: subprocess.run([str(PY), *cmd], cwd=HERE, check=False)
    elif kind == "chatbot_simple":
        choice = input("1) Streamlit app  2) CLI : ").strip()
        setup()
        cmd = (["-m","streamlit","run","app.py"] if choice=="1" else ["main.py"] if choice=="2" else [])
        if cmd: subprocess.run([str(PY), *cmd], cwd=HERE, check=False)
    else:
        print("No launcher configured.")
    input("\nFinished. Press Enter to close.")

if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: print("\nStopped.")
    except subprocess.CalledProcessError as exc:
        print(f"\nSetup failed with exit code {exc.returncode}.")
        input("Press Enter to close.")
