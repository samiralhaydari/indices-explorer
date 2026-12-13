# Indices Explorer

A bilingual (English / Bahasa Melayu), mobile-first mathematics learning prototype for the KSSM Form 3 topic **Indices**. The app includes three adaptive practice zones, a short diagnostic, eight mathematical thinking activities (TWM.01–TWM.08), immediate feedback, hints, and local progress tracking.

## Technology and hosting

- **Python logic:** `main.py`, `logic.py`, and `question_bank.py`.
- **Browser runtime:** [PyScript](https://docs.pyscript.net/latest/) runs Python in the browser.
- **Presentation:** `index.html` and `styles.css`.
- **Hosting:** GitHub Pages (static hosting). No Python server, backend, database, API key, or student login is required.

GitHub Pages serves static files; it does not run a Python web server. PyScript allows the app's Python code to run in the visitor's browser, so this architecture is compatible with GitHub Pages. An internet connection is needed to load the PyScript runtime from its CDN.

## Run locally on Windows / macOS / Linux

1. Install Python 3 if it is not already installed.
2. Open a terminal in this project folder.
3. Run:

   ```bash
   python run_local.py
   ```

4. Open `http://127.0.0.1:8000` in a modern browser.

You can also run `python -m http.server 8000` from this folder.

## Deploy to GitHub Pages (browser workflow)

1. Sign in to GitHub and create a **new public repository** named `indices-explorer` (or another name you prefer).
2. Upload the contents of this folder to the repository's `main` branch. Keep the `.github/workflows/pages.yml` file and `.nojekyll` file in place. If the upload interface hides dot-folders, create the workflow file using **Add file → Create new file** and enter the path `.github/workflows/pages.yml`.
3. Open the repository's **Settings → Pages**.
4. Under **Build and deployment → Source**, select **GitHub Actions**.
5. Open the **Actions** tab and wait for **Deploy Indices Explorer to GitHub Pages** to finish successfully.
6. Your app will be published at:

   `https://YOUR-GITHUB-USERNAME.github.io/indices-explorer/`

   Replace `YOUR-GITHUB-USERNAME` with your GitHub username and `indices-explorer` with your repository name.

Every push to `main` will trigger a new deployment.

## Project files

```text
indices-explorer/
├── index.html                 # App layout and PyScript loader
├── styles.css                 # Responsive visual design
├── main.py                    # Python UI and interaction logic
├── logic.py                   # Pure Python assessment helpers
├── question_bank.py            # Bilingual questions and TWM activities
├── run_local.py                # Local preview server
├── tests/
│   └── test_logic.py           # Basic Python unit tests
├── .github/workflows/pages.yml # Automatic GitHub Pages deployment
└── .nojekyll
```

## Test the Python question bank

From this folder, run:

```bash
python -m unittest discover -s tests -v
```

## Learning design

The three practice zones are proposed learning pathways aligned broadly with KSSM Form 3 Indices and PL1–PL6 progression:

- **Explorer (PL1–PL2):** index notation, base and index, repeated multiplication, basic evaluation.
- **Investigator (PL3–PL4):** multiplication and division laws, power of a power, zero and negative indices, fractional indices and routine application.
- **Mastermind (PL5–PL6):** combined laws, error analysis, justification and non-routine problem-solving.

The zones are practice recommendations, not official KPM performance-level decisions. The short diagnostic is formative only. A teacher should validate the question bank, learning sequence, language, and alignment with the current school scheme of work before classroom use.

## Data and privacy

Progress is stored in the browser's local storage on the student's device. The prototype does not collect names, email addresses, or student records and does not transmit scores to a server. Clearing browser site data may remove saved progress.

## Current prototype limitations

- The question bank is predefined; it is not generated dynamically by a live AI model.
- The diagnostic is a short recommendation tool, not a validated placement test.
- Progress is device/browser-specific; there is no teacher dashboard or cross-device synchronisation.
- PyScript is loaded from a CDN, so the first page load requires an internet connection.
- The app is a teaching prototype and has not yet undergone a student usability study or formal curriculum validation.

## 10-minute presenter guide

See [`DEMO_10_MIN.md`](./DEMO_10_MIN.md) for a timed live-demonstration plan and four prepared ChatGPT prompts.

## Curriculum reference

The standards list follows the KSSM Mathematics Form 3 DSKP, Topic 1.0 Indices: Standards 1.1.1–1.1.2 and 1.2.1–1.2.7. The DSKP notes that exploratory activities for Standards 1.2.1–1.2.3 use integer indices. The prototype's diagnostic and three zones are proposed formative-learning supports, not official KPM placement or performance-level decisions.
