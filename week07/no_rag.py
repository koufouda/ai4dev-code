"""Διάλεξη 13, άνοιγμα: η Πυθία χωρίς έγγραφα. Τι απαντά για πράγματα που ξέρει μόνο το e-shop;

Χρήση:  python no_rag.py
        python no_rag.py "Τι σημαίνει το σφάλμα E05 στη ΜΠ-001;"
        python no_rag.py --model ollama_chat/gemma3:4b      (άλλο μοντέλο· προεπιλογή το MODEL)
"""
import sys
from pythia_rag import MODEL, completion, option

model = option(sys.argv, "--model", MODEL)
question = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "Πόσους μήνες εγγύηση έχει η μηχανή espresso Αστέρι ΜΠ-001 και τι δεν καλύπτει;"
system = "Είσαι η Πυθία, βοηθός του e-shop «Μπρίκι». Απαντάς σύντομα, στα ελληνικά."
resp = completion(model=model, messages=[{"role": "system", "content": system}, {"role": "user", "content": question}], num_retries=3)
print("Μοντέλο:", model)
print("Ερώτηση:", question)
print("\nΠυθία (χωρίς έγγραφα):", resp.choices[0].message.content)
