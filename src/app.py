"""
app.py
FastAPI backend exposing:
  POST /index   – add a reference document to the corpus
  POST /analyze – compare a submission against all indexed documents
  GET  /corpus  – list indexed documents
  DELETE /corpus/{doc_id} – remove a document
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Optional
import uvicorn

from src.detector import detect

app = FastAPI(
    title="Plagiarism Detector API",
    description="String Matching Algorithms: KMP, Rabin-Karp, Winnowing, TF-IDF",
    version="1.0.0",
)

# Allow React frontend to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory corpus: {doc_id: raw_text}
CORPUS: Dict[str, str] = {}


# ── Request / Response models ─────────────────────────────────────────────────

class IndexRequest(BaseModel):
    doc_id: str
    text: str

class AnalyzeRequest(BaseModel):
    submission_text: str
    submission_name: Optional[str] = "submission"
    top_k: Optional[int] = 5


# ── Endpoints ─────────────────────────────────────────────────────────────────

@app.get("/")
def root():
    return {"message": "Plagiarism Detector API is running ✅", "corpus_size": len(CORPUS)}


@app.post("/index")
def index_document(req: IndexRequest):
    """Add a reference document to the in-memory corpus."""
    if not req.doc_id.strip():
        raise HTTPException(400, "doc_id cannot be empty")
    CORPUS[req.doc_id] = req.text
    return {"ok": True, "doc_id": req.doc_id, "corpus_size": len(CORPUS)}


@app.get("/corpus")
def list_corpus():
    """List all indexed document IDs."""
    return {"documents": list(CORPUS.keys()), "count": len(CORPUS)}


@app.delete("/corpus/{doc_id}")
def delete_document(doc_id: str):
    if doc_id not in CORPUS:
        raise HTTPException(404, f"Document '{doc_id}' not found")
    del CORPUS[doc_id]
    return {"ok": True, "removed": doc_id}


@app.post("/analyze")
def analyze(req: AnalyzeRequest):
    """
    Compare submission against all indexed documents.
    Returns top-k most similar with scores.
    """
    if not CORPUS:
        raise HTTPException(400, "Corpus is empty. Index some documents first via POST /index")

    results = []
    for doc_id, ref_text in CORPUS.items():
        report = detect(
            submission_text=req.submission_text,
            reference_text=ref_text,
            submission_name=req.submission_name or "submission",
            reference_name=doc_id,
        )
        results.append({
            "doc_id": doc_id,
            "overall_score": report["scores"]["overall"],
            "risk_label": report["scores"]["risk_label"],
            "exact_coverage_pct": report["scores"]["exact_coverage_pct"],
            "winnow_overlap_pct": report["scores"]["winnow_overlap_pct"],
            "tfidf_cosine": report["scores"]["tfidf_cosine"],
            "jaccard": report["scores"]["jaccard"],
            "matched_phrases": report["matched_phrases"][:5],
        })

    results.sort(key=lambda x: -x["overall_score"])
    top = results[:req.top_k]

    overall = int(sum(r["overall_score"] for r in top) / max(1, len(top))) if top else 0

    from src.scoring import risk_label
    return {
        "submission": req.submission_name,
        "overall_score": overall,
        "risk_label": risk_label(overall),
        "top_results": top,
        "total_compared": len(results),
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
