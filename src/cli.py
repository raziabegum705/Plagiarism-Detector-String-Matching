"""
cli.py
Command-line interface for the plagiarism detector.
"""

import os
import argparse
from src.detector import detect_from_files
from src.report import print_report, save_report


def run_cli(args=None):
    parser = argparse.ArgumentParser(
        description="Plagiarism Detector Using String Matching Algorithms"
    )
    parser.add_argument("submission", nargs="?", help="Path to submitted document (.txt)")
    parser.add_argument("reference", nargs="?", help="Path to reference document (.txt)")
    parser.add_argument("--save", action="store_true", help="Save report to reports/ folder")
    parsed = parser.parse_args(args)

    # Prompt if no args given
    if not parsed.submission:
        print("\n📂  Plagiarism Detector CLI")
        parsed.submission = input("  Enter path to SUBMISSION file: ").strip()
    if not parsed.reference:
        parsed.reference = input("  Enter path to REFERENCE file : ").strip()

    if not os.path.exists(parsed.submission):
        print(f"❌  Submission file not found: {parsed.submission}")
        return
    if not os.path.exists(parsed.reference):
        print(f"❌  Reference file not found: {parsed.reference}")
        return

    print(f"\n🔍  Analyzing...")
    report = detect_from_files(parsed.submission, parsed.reference)
    print_report(report)

    if parsed.save or input("  Save report to file? (y/n): ").strip().lower() == "y":
        path = save_report(report)
        print(f"  ✅  Report saved: {path}\n")
