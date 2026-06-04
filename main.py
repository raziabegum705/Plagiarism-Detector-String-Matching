"""
Plagiarism Detector Using String Matching Algorithms
Entry point - run this to launch the full application.
"""

import subprocess
import sys
import os

def main():
    print("=" * 60)
    print("  Plagiarism Detector - String Matching Algorithms")
    print("=" * 60)
    print("\nChoose mode:")
    print("  1. CLI  - Run comparison in terminal")
    print("  2. API  - Start FastAPI backend server")
    print("  3. WEB  - Open web dashboard (needs API running)")
    print("  4. DEMO - Run a quick demo comparison")
    choice = input("\nEnter choice (1/2/3/4): ").strip()

    if choice == "1":
        from src.cli import run_cli
        run_cli()
    elif choice == "2":
        print("\nStarting FastAPI server at http://localhost:8000 ...")
        print("Press Ctrl+C to stop.\n")
        subprocess.run([sys.executable, "-m", "uvicorn", "src.app:app", "--reload", "--port", "8000"])
    elif choice == "3":
        import webbrowser
        path = os.path.abspath("frontend/index.html")
        webbrowser.open(f"file://{path}")
        print(f"Opened: file://{path}")
    elif choice == "4":
        from src.demo import run_demo
        run_demo()
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
