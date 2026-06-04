# 🔍 Plagiarism Detector Using String Matching Algorithms

> A multi-stage plagiarism detection pipeline built with classic DSA concepts: KMP, Rabin-Karp, Winnowing, TF-IDF Cosine, and n-gram Jaccard similarity.

---

## 📌 Project Overview

This project implements a complete plagiarism detection system that compares submitted documents against reference documents using layered string-matching algorithms. It includes a Python backend, a FastAPI REST API, and a standalone web dashboard.

**Pipeline:** `Input Docs → Preprocess → Exact Match (KMP/RK) → Winnow Fingerprints → TF-IDF Cosine → Jaccard → Blended Score → Report`

---

## 🧠 DSA Concepts Used

| Concept | Algorithm | Purpose |
|---|---|---|
| String Matching | **KMP** (Knuth-Morris-Pratt) | Exact sentence-level pattern search O(n+m) |
| Hashing + Sliding Window | **Rabin-Karp** | Windowed rolling hash matching |
| Fingerprinting | **Winnowing** | Near-duplicate detection with k-shingles |
| Set Operations | **n-gram Jaccard** | Surface-level set overlap |
| Vector Space Model | **TF-IDF Cosine** | Paraphrase-level similarity |
| Arrays | **LPS Array (KMP)** | Failure function for KMP |

---

## 📁 Folder Structure

```
Plagiarism-Detector-String-Matching/
│
├── main.py               ← Entry point (CLI / API / Demo)
├── requirements.txt      ← Python dependencies
├── .gitignore
├── README.md
│
├── src/
│   ├── __init__.py
│   ├── preprocess.py     ← Text normalization + offset map
│   ├── exact.py          ← KMP + Rabin-Karp algorithms
│   ├── winnow.py         ← k-shingling + Winnowing fingerprints
│   ├── similarity.py     ← n-gram Jaccard + TF-IDF cosine
│   ├── scoring.py        ← Blended 0-100 score
│   ├── report.py         ← Report builder + printer
│   ├── detector.py       ← Full pipeline orchestrator
│   ├── app.py            ← FastAPI backend
│   ├── cli.py            ← CLI interface
│   └── demo.py           ← Quick demo
│
├── documents/
│   ├── reference.txt                ← Sample reference
│   ├── submitted_high_plagiarism.txt
│   └── submitted_original.txt
│
├── frontend/
│   └── index.html        ← Standalone web dashboard (no build needed)
│
├── outputs/              ← Generated outputs
├── reports/              ← Saved JSON reports
└── docs/                 ← Additional documentation
```

---

## ⚙️ How to Run (VS Code)

### Step 1 — Clone / Open the project

```bash
# Open terminal in VS Code (Ctrl+`)
cd Plagiarism-Detector-String-Matching
```

### Step 2 — Create virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Run

```bash
# Interactive menu (CLI / API / Demo)
python main.py

# OR — run demo directly
python -c "from src.demo import run_demo; run_demo()"

# OR — run CLI directly
python -m src.cli documents/submitted_high_plagiarism.txt documents/reference.txt

# OR — start API server
uvicorn src.app:app --reload --port 8000
```

### Step 5 — Open Web Dashboard

Open `frontend/index.html` in any browser (double-click or use Live Server in VS Code).

To connect to the API backend, start the server (step 4) then click **API Configuration** in the dashboard and click **Test Connection**.

---

## 🌐 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| POST | `/index` | Add reference document to corpus |
| GET | `/corpus` | List indexed documents |
| DELETE | `/corpus/{doc_id}` | Remove a document |
| POST | `/analyze` | Compare submission vs corpus |

**Example — Index a document:**
```bash
curl -X POST http://localhost:8000/index \
  -H "Content-Type: application/json" \
  -d '{"doc_id": "ref1", "text": "Your reference text here..."}'
```

**Example — Analyze:**
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"submission_text": "Submitted text here...", "top_k": 3}'
```

---

## 📊 Score Interpretation

| Score | Risk Level | Action |
|---|---|---|
| 85–100 | 🔴 HIGH RISK | Likely plagiarized |
| 65–84 | 🟠 MODERATE | Review recommended |
| 35–64 | 🟡 LOW | Minor similarity |
| 0–34 | 🟢 CLEAN | Likely original |

**Blended formula:**
```
score = 40% × exact_coverage + 30% × winnow_overlap + 20% × tfidf_cosine + 10% × jaccard
```

---

## 🚀 GitHub Push Steps

```bash
# 1. Initialize git
git init
git add .
git commit -m "feat: initial plagiarism detector with KMP, Rabin-Karp, Winnowing"

# 2. Create repo on GitHub (name: Plagiarism-Detector-String-Matching)

# 3. Connect and push
git remote add origin https://github.com/YOUR_USERNAME/Plagiarism-Detector-String-Matching.git
git branch -M main
git push -u origin main
```

**Suggested commit messages for day-wise workflow:**
```
Day 1:  feat: project setup and sample documents
Day 2:  feat: text preprocessing with offset map
Day 3:  feat: KMP algorithm with LPS array
Day 4:  feat: Rabin-Karp rolling hash windowed matching
Day 5:  feat: winnowing fingerprints + similarity scoring
Day 6:  feat: FastAPI backend + web dashboard + full README
```

**Repo Tags:** `dsa`, `plagiarism-detection`, `kmp-algorithm`, `rabin-karp`, `string-matching`, `python`, `fastapi`, `nlp`, `portfolio`

---

## 🎯 Learning Outcomes

- Implement KMP with LPS (failure function) from scratch
- Build rolling hash (Rabin-Karp) for substring search
- Apply winnowing fingerprinting for near-duplicate detection
- Understand TF-IDF vector space model
- Combine multiple signals into a weighted score
- Build and document a full-stack Python project

---

## 📝 Interview Q&A (Top 5)

**Q: Explain this project.**
> A multi-stage plagiarism detector. Stage 1: KMP finds exact sentence matches in O(n+m). Stage 2: Rabin-Karp slides a 40-char rolling hash window to extract matched phrases. Stage 3: Winnowing generates k-shingle fingerprints to detect near-duplicates. Stage 4: TF-IDF cosine and Jaccard catch paraphrase-level reuse. All four signals are blended into a 0–100 score.

**Q: What is the LPS array in KMP?**
> Longest Prefix Suffix array. lps[i] stores the length of the longest proper prefix of pattern[0..i] which is also a suffix. This allows KMP to skip re-comparing characters, giving O(n+m) time.

**Q: How does Rabin-Karp avoid O(nm) comparisons?**
> Rolling hash — the hash of window[i+1..i+w] is computed from window[i..i+w-1] in O(1) by subtracting the contribution of the leftmost character and adding the new one. Only hash-matching windows undergo direct comparison.

**Q: What is Winnowing?**
> A fingerprinting algorithm. It generates overlapping k-word shingles, hashes each, then slides a window of size w = t-k+1 over the hashes keeping only the minimum per window. This guarantees any match ≥ t tokens is detected while suppressing noise.

**Q: How do you calculate plagiarism percentage?**
> Blended score: 40% exact character coverage (KMP/RK) + 30% winnow fingerprint overlap + 20% TF-IDF cosine + 10% Jaccard. Each sub-score is in [0,1]; multiply by 100 for percentage.

---

*Built as a DSA portfolio project. Open to contributions and improvements.*
