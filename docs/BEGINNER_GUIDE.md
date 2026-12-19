# Complete Beginner's Guide (No Coding or AI Agent Experience Needed)

If this is your first time using **Antigravity (AGY)** and you have never touched a terminal, Python, or Git, follow these simple steps.

---

## Step 1: Install Basic Tools on Windows

1. **Antigravity (AGY):** Make sure Antigravity is installed and you are signed in.
2. **Python (used to assemble your formatted Word document):**
   - Download the latest Python 3.10+ installer from <https://www.python.org/downloads/>.
   - **IMPORTANT during setup:** On the very first installer screen, check **"Add Python to PATH"** before clicking *Install Now*.
3. **Zotero Desktop (for live Word citations & Bibliography):**
   - Download and install from <https://www.zotero.org/download/> (automatically adds the *Zotero* tab to Microsoft Word).
   - Open Zotero -> **Edit -> Settings (Preferences) -> Advanced -> General** -> check **"Allow other applications on this computer to communicate with Zotero"**.
4. **Microsoft Word:** Used at the final step to open the generated `.docx` file and click **Zotero -> Refresh**.

---

## Step 2: Open This Folder in Antigravity

1. If you downloaded a `.zip` file, right-click it -> **Extract All...** into your workspace folder (e.g., `D:\My_Thesis\`).
   If you used Git, clone the repository to `D:\My_Thesis\`.
2. Open **Antigravity (AGY)**.
3. Click **File -> Open Folder...** and select `D:\My_Thesis\` (you should see `README.md`, `AGENTS.md`, and `01. Literature/` inside).

---

## Step 3: Start Chatting with AGY

You **never need to memorize commands**. Open the AGY chat panel and send whichever message matches your starting point:

* **If you have zero idea what to write about yet:**
  > *"Hi, I'm a PKN STAN student and I have no idea what topic to write my thesis on yet. Please check my setup and guide me from zero."*

* **If you already have a rough area of interest or PKL/KTTA topic:**
  > *"Hi, I'm in the [your study program] program at PKN STAN and previously wrote a KTTA / interned on [topic]. Please suggest realistic thesis topics with accessible data that comply with PER-9/PKN/2020."*

* **If your advisor already approved a title:**
  > *"Hi, my thesis title is already approved: '[your title]'. Please check my setup and help me start gathering literature and building the blueprint."*

* **If you already have a Thesis Blueprint / Outline:**
  > *"Hi, I already have a thesis blueprint/outline in [file path or attached text]. Please review and align it, check what literature or voice samples are still needed, then continue writing Chapters I–III through the final thesis."*

* **If you already passed Proposal (have Chapters I–III) and need Data Analysis + Chapters IV–V:**
  > *"Hi, I already have my Proposal (Chapters I–III) and my dataset in `02. Data & Analysis/`. Please audit my Chapters I–III, run the analysis, write Chapters IV–V, and compile `Complete_Thesis.docx`."*

* **If you just need your Proposal Consultation Form (`Formulir Konsultasi Proposal.docx`) ready to sign:**
  > *"Hi, please generate `Formulir_Konsultasi_Proposal.docx` for my proposal submission. Tell me what guidance dates and discussion details you need, or check my attached guidance screenshot/notes."*

* **If you already finished Chapters I–V and just need humanizing, compliance audits, or Word `.docx` formatting:**
  > *"Hi, I already drafted Chapters I–V in `03. Drafts/`. Please polish the Indonesian prose, run compliance/anti-plagiarism checks, link citations, and export the final `.docx`."*

---

## Tips for Working Smoothly with AGY

1. **Always speak up if anything sounds too technical:** Just say *"Explain that in simple words"* or *"Pick the best option for me."*
2. **Never invent numbers or PDFs:** Put your journal PDFs, regulations (PMK/UU/PER), and Excel datasets inside `01. Literature/` and `02. Data & Analysis/`, then tell AGY the filenames.
3. **Prepare 1 past writing sample (Phase 3):** Drop 1–2 of your own previous works (such as your Diploma III KTTA or a course paper) into `05. Voice Reference/` so AGY learns your natural writing rhythm rather than sounding robotic.
4. **Optional Presentation Slides (After Proposal or Final Thesis):** Need slides for Seminar Proposal or Sidang Skripsi? Pick between **3 options**: (1) **Default PKN STAN Editorial Design**, (2) your **Own Custom `.pptx`/Image Design** (`templates/custom_pptx_reference/`), or (3) paste your **Canva Link** directly — in Antigravity, your agent shows a **2-click Canva Sign-In card** right in chat (no terminal or API key needed), then edits your deck cleanly with real aligned tables, crisp bold/regular typography, Unicode math, seamless illustrations, `300 DPI` charts, anti-AI prose, Indonesian speaker notes, and slide-by-slide visual QA.
5. **Pick up anytime:** Progress is automatically saved in `PROJECT_STATUS.md`. In any new chat, simply say *"Continue my thesis progress"* to resume right where you stopped.
6. **Upgrade without losing drafts:** Already installed an earlier version of this kit? Run `python scripts/update_kit.py` (or ask AGY to download & run `https://raw.githubusercontent.com/adamfadhlurahman/agy-skripsi-stun/main/scripts/update_kit.py`) to add Phase 5B/7B PPTX & Canva support while keeping all your folders (`01.`–`05.`), `thesis_config.json`, `PROJECT_STATUS.md`, and `voice-penulis-id.md` safe.
