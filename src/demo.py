"""
demo.py
Quick demo: creates sample documents and runs detection.
No file setup needed — shows the pipeline end-to-end.
"""

from src.detector import detect
from src.report import print_report, save_report


REFERENCE = """
Machine learning is a subset of artificial intelligence that provides systems the
ability to automatically learn and improve from experience without being explicitly
programmed. Machine learning focuses on the development of computer programs that
can access data and use it to learn for themselves.

The process begins with observations or data, such as examples, direct experience,
or instruction, so that computers can learn to recognize patterns in data and make
better decisions in the future. The primary aim is to allow the computers to learn
automatically without human intervention or assistance and adjust actions accordingly.

Supervised learning, unsupervised learning, and reinforcement learning are the three
main types of machine learning methods. Each type has its own strengths and is suited
to different kinds of problems. Deep learning is a specialized subset of machine
learning that uses neural networks with many layers.
"""

SUBMISSION_HIGH = """
Machine learning is a subset of artificial intelligence that provides systems the
ability to automatically learn and improve from experience without being explicitly
programmed. It focuses on the development of computer programs that can access data
and use it to learn for themselves.

The process starts with observations or data, such as examples, direct experience,
or instruction, so that computers can learn to recognize patterns and make better
decisions. The primary aim is to allow computers to learn automatically without
human intervention and adjust actions accordingly.

Supervised learning, unsupervised learning, and reinforcement learning are the three
main types of machine learning. Each type has its own strengths and suits different
problems. Deep learning is a specialized subset using neural networks with many layers.
"""

SUBMISSION_LOW = """
Neural networks have transformed the field of computing in recent years. These systems,
inspired by the structure of biological brains, can perform complex tasks that were
previously thought to be exclusively within the domain of human intelligence.

Modern approaches to pattern recognition rely heavily on large datasets and powerful
hardware accelerators. Researchers continue to push the boundaries of what is possible
with these technologies, exploring new architectures and training methods every year.
"""


def run_demo():
    print("\n" + "=" * 60)
    print("  DEMO: Plagiarism Detector — String Matching Algorithms")
    print("=" * 60)

    print("\n[TEST 1] High-plagiarism submission...")
    r1 = detect(SUBMISSION_HIGH, REFERENCE,
                submission_name="high_plagiarism.txt",
                reference_name="reference.txt")
    print_report(r1)

    print("\n[TEST 2] Original submission (low similarity)...")
    r2 = detect(SUBMISSION_LOW, REFERENCE,
                submission_name="original_submission.txt",
                reference_name="reference.txt")
    print_report(r2)

    save = input("Save reports? (y/n): ").strip().lower()
    if save == "y":
        p1 = save_report(r1)
        p2 = save_report(r2)
        print(f"  Saved: {p1}")
        print(f"  Saved: {p2}")
