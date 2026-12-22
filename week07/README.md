# Εβδομάδα 7 · RAG

Κώδικας για τις διαλέξεις 13 (εισαγωγή και επεξεργασία εγγράφων) και 14 (βελτίωση ανάκτησης).

Για κάθε αρχείο `.py` υπάρχει ένα `.txt` με το ίδιο όνομα: τι κάνει και πώς το τρέχετε.

## 1. Εργαλεία

Αναλυτικές οδηγίες για Windows 11 και Linux: [INSTALL.md](../INSTALL.md) στο repository του μαθήματος. Σύντομα:

| Εργαλείο | Windows 11 (PowerShell) | Linux (Ubuntu/Debian) |
|---|---|---|
| Python 3.13 (Linux: 3.11+) | `winget install -e --id Python.Python.3.13` | `sudo apt install python3 python3-venv python3-pip` |
| PyCharm | `winget install -e --id JetBrains.PyCharm` | `sudo snap install pycharm --classic` |
| Ollama | `winget install -e --id Ollama.Ollama` | `curl -fsSL https://ollama.com/install.sh \| sh` |

Τοπικά μοντέλα που χρειάζεται αυτή η εβδομάδα (μία φορά):

```
ollama pull gemma3:4b
ollama pull llama3.2:1b
ollama pull embeddinggemma
```

Στα Windows, αν το `python` ανοίγει το Microsoft Store: Ρυθμίσεις → Εφαρμογές → Ρυθμίσεις για προχωρημένους → Ψευδώνυμα εκτέλεσης εφαρμογών, και κλείστε τα python.exe / python3.exe.

## 2. Στήσιμο στο PyCharm (μία φορά για αυτή την εβδομάδα)

Ένας φάκελος για όλο το μάθημα, **εκτός** Google Drive/OneDrive (`C:\ai4dev` ή `~/ai4dev`). Αντιγράψτε αυτόν τον φάκελο μέσα του ως `week07`. Κάθε εβδομάδα είναι χωριστό project του PyCharm με το δικό της εικονικό περιβάλλον (`.venv`).

1. PyCharm → **File → Open** → `C:\ai4dev\week07` (ή `~/ai4dev/week07`) → **Trust Project**.
2. Στο μήνυμα που εμφανίζεται: **Create a virtual environment using requirements.txt**. Location: `C:\ai4dev\week07\.venv`, Base interpreter: Python 3.13, τύπος **Virtualenv** (όχι uv ή conda) → OK. Τα πακέτα εγκαθίστανται μόνα τους (μπάρα κάτω δεξιά).
3. Αν δεν εμφανιστεί το μήνυμα: κάτω δεξιά, πάνω στον interpreter → **Add Interpreter… → Add Local Interpreter… → Virtualenv** → OK, και μετά ανοίξτε το `requirements.txt` και πατήστε **Install requirements**.

Έλεγχος, στο **Terminal** του PyCharm (Alt+F12). Η γραμμή πρέπει να ξεκινά με `(.venv)`:

```
python -c "import sys; print(sys.prefix)"      # πρέπει να δείχνει …week07\.venv
python check.py
```

Αν λείπει το `(.venv)`: Settings → Tools → Terminal → τσεκ **Activate virtualenv** και νέο tab. Στα Windows, αν βγει σφάλμα για «execution policy»: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

## 3. Κλειδιά API (.env)

1. Κλειδί Anthropic: platform.claude.com → Settings → API keys → Create key. Χρειάζεται υπόλοιπο σε credits (Billing). Βάλτε και όριο δαπάνης.
2. Αντιγράψτε το `.env.example` ως `.env` στον **γονικό** φάκελο (`C:\ai4dev\.env` ή `~/ai4dev/.env`). Τα scripts κάθε εβδομάδας το βρίσκουν εκεί.
   - Windows: `copy .env.example ..\.env` και μετά `notepad ..\.env`
   - Linux: `cp .env.example ../.env` και μετά `nano ../.env`
3. Γράψτε το κλειδί μετά το `ANTHROPIC_API_KEY=`, χωρίς κενά και χωρίς εισαγωγικά. Τα υπόλοιπα κλειδιά (OpenAI, Gemini) είναι προαιρετικά.
4. Τρέξτε `python check.py`: δείχνει αν βρήκε κλειδί, ποτέ την τιμή του.

Οι υπόλοιπες ρυθμίσεις (μοντέλα κ.λπ.) είναι στο `settings.env` αυτού του φακέλου, με **ψεύτικα** κλειδιά, ώστε να μπορεί να φαίνεται στην οθόνη. Ο κώδικας διαβάζει πρώτα το `settings.env` και μετά το `.env` με `override=True`, οπότε τα αληθινά κλειδιά αντικαθιστούν τα ψεύτικα.

**Το `.env` δεν μπαίνει ποτέ σε Drive, email, chat ή GitHub, και δεν φαίνεται ποτέ στην οθόνη.** Αν διαρρεύσει, ακυρώστε το κλειδί αμέσως από την κονσόλα.

## 4. Τα αρχεία της εβδομάδας

### Τα έγγραφα (docs/)

Τέσσερα φανταστικά έγγραφα του e-shop «Μπρίκι»: εγχειρίδιο της μηχανής ΜΠ-001 (PDF), πολιτική εγγύησης και service (PDF),
όροι πώλησης (Word), πολιτική απορρήτου (Word). Βάλτε δίπλα τους τα δικά σας PDF ή Word και τρέξτε ξανά το `ingest.py`.

### Διάλεξη 13

| Αρχείο | Τι κάνει |
|---|---|
| pythia_rag.py | Όλες οι κοινές συναρτήσεις (διάβασμα, καθάρισμα, κομμάτια, βάση, αναζήτηση, απάντηση) |
| no_rag.py | Η Πυθία χωρίς έγγραφα |
| read_doc.py | Τι «βλέπει» η Python σε ένα PDF ή Word |
| clean_demo.py | Πριν και μετά το καθάρισμα |
| chunk_demo.py | Πώς κόβουμε σε κομμάτια (`--naive`, `--size`, `--overlap`, `--file`) |
| ingest.py | Όλα τα έγγραφα στη βάση |
| ask.py | Ερωτήσεις στα έγγραφα (`--show`, `--method`, `--rerank`, `--k`) |
| app_rag.py | API: `/upload` και `/ask` (`uvicorn app_rag:app --reload`) |

### Διάλεξη 14

| Αρχείο | Τι κάνει |
|---|---|
| compare.py | Η ίδια ερώτηση με vector, BM25, hybrid |
| bm25_demo.py | Αναζήτηση λέξεων και κανονικοποίηση για ελληνικά |
| rerank_demo.py | Reranking με LLM |
| eval_retrieval.py | hit@1, hit@k, MRR στο `rag_cases.json` (`--all`, `--method`, `--rerank`, `--size`, `--no-stem`) |

Όλες οι εντολές με τη σειρά των διαφανειών: `questions.txt`.

### Για το project σας

Αντιγράψτε τον φάκελο, βάλτε τα δικά σας έγγραφα στο `docs/`, γράψτε τις δοκιμές σας στο `rag_cases.json`
(ερώτηση, φράση που πρέπει να υπάρχει στο σωστό κομμάτι, αρχείο) και τρέξτε `python eval_retrieval.py --all`.

### Ασφάλεια

Χωρίς προσωπικά ή εμπιστευτικά έγγραφα. Τα embeddings γίνονται τοπικά, αλλά τα κομμάτια που βρίσκει η αναζήτηση
στέλνονται στο μοντέλο συνομιλίας για την απάντηση. Το `.env` δεν μπαίνει ποτέ σε zip ή κοινόχρηστο φάκελο.

### Ρυθμίσεις: settings.env και .env

- **`settings.env`** (σε αυτόν τον φάκελο): μοντέλα και ρυθμίσεις, με **ψεύτικα** κλειδιά. Μπορεί να φαίνεται στην οθόνη.
- **`.env`** (στο `C:\ai4dev`, ένα για όλες τις εβδομάδες): **μόνο** τα αληθινά κλειδιά. Φτιάχνεται από το `.env.example`: `copy .env.example ..\.env` και μετά `notepad ..\.env`.
- Ο κώδικας διαβάζει πρώτα το `settings.env` και μετά το `.env` με `override=True`: τα αληθινά κλειδιά αντικαθιστούν τα ψεύτικα. Μια ρύθμιση (π.χ. `MODEL`) που ορίζετε στο terminal με `set` κερδίζει το `settings.env`· ένα κλειδί όμως το παίρνει πάντα από το `.env`.
