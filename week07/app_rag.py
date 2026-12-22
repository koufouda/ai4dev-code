"""Διάλεξη 13: η Πυθία ως API. Ανεβάζετε έγγραφο, ρωτάτε, παίρνετε απάντηση με πηγές.

Χρήση:  uvicorn app_rag:app --reload
        και στον browser: http://127.0.0.1:8000/docs
        /upload: size και overlap (πώς κόβεται το έγγραφο σε κομμάτια)
        /ask: k, method, model και show (τι κομμάτια, ποια αναζήτηση, ποιο μοντέλο)
        DELETE /documents/{name}: σβήνει ένα έγγραφο από τη βάση και από τον φάκελο docs/
"""
import os
from typing import Literal
from fastapi import FastAPI, UploadFile, HTTPException, Query
from pydantic import BaseModel, Field
from pythia_rag import MODEL, add_document, load_index, search, answer, open_db, DOCS_DIR

app = FastAPI(title="Πυθία: ερωτήσεις στα έγγραφά σας")

class Question(BaseModel):
    question: str
    k: int = Field(4, ge=1, le=100)
    method: Literal["hybrid", "vector", "bm25"] = "hybrid"
    model: str = MODEL
    show: bool = False

@app.post("/upload")
def upload(file: UploadFile, size: int = Query(800, ge=100, le=100000), overlap: int = Query(150, ge=0)):
    if overlap >= size:
        raise HTTPException(status_code=400, detail="Το overlap πρέπει να είναι μικρότερο από το size")
    name = os.path.basename(file.filename)
    if not name.lower().endswith((".pdf", ".docx")):
        raise HTTPException(status_code=400, detail="Μόνο αρχεία .pdf ή .docx")
    path = os.path.join(DOCS_DIR, name)
    with open(path, "wb") as f:
        f.write(file.file.read())
    chunks = add_document(path, size, overlap)
    if chunks == 0:
        raise HTTPException(status_code=422, detail="Δεν βρέθηκε κείμενο στο αρχείο (μήπως είναι σκαναρισμένο;)")
    return {"file": name, "chunks": chunks, "size": size, "overlap": overlap}

@app.post("/ask")
def ask(q: Question):
    index = load_index()
    if index is None:
        raise HTTPException(status_code=404, detail="Δεν υπάρχουν έγγραφα. Ανεβάστε πρώτα με το /upload.")
    results = search(index, q.question, q.method, q.k)
    text, cost = answer(q.question, results, q.model)
    reply = {"answer": text, "sources": [f"{c['source']} ({c['place']})" for _, c in results], "model": q.model, "method": q.method, "k": len(results), "cost": cost}
    if q.show:
        reply["chunks"] = [{"score": round(float(score), 3), "source": c["source"], "place": c["place"], "text": c["text"]} for score, c in results]
    return reply

@app.delete("/documents/{name}")
def delete_document(name: str):
    name = os.path.basename(name)
    if not name.lower().endswith((".pdf", ".docx")):
        raise HTTPException(status_code=400, detail="Μόνο αρχεία .pdf ή .docx")
    collection = open_db()
    ids = collection.get(where={"source": name}, include=[])["ids"]
    path = os.path.join(DOCS_DIR, name)
    if not ids and not os.path.exists(path):
        raise HTTPException(status_code=404, detail=f"Δεν υπάρχει έγγραφο με όνομα {name}")
    collection.delete(where={"source": name})
    if os.path.exists(path):
        os.remove(path)
    return {"file": name, "deleted_chunks": len(ids)}
