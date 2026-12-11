
from pathlib import Path
import argparse

# Change this if you want the workspace somewhere else.
DEFAULT_ROOT = Path.home() / "Documents" / "nlp-45-days"

folders = [
    "00_start_here/roadmap",
    "00_start_here/tracker",
    "00_start_here/daily_journal",
    "00_start_here/weekly_reviews",
    "00_start_here/research_log",

    "01_learning_phases/phase_1_foundations",
    "01_learning_phases/phase_2_classical_nlp",
    "01_learning_phases/phase_3_machine_learning",
    "01_learning_phases/phase_4_deep_learning",
    "01_learning_phases/phase_5_transformers",
    "01_learning_phases/phase_6_llms",
    "01_learning_phases/phase_7_rag_and_deployment",
    "01_learning_phases/phase_8_research_and_final_project",

    "02_projects/project_1_sentiment_analysis",
    "02_projects/project_2_research_paper_explorer",
    "02_projects/project_3_pdf_research_assistant",
    "02_projects/project_4_human_llm_evaluation",

    "03_research/papers_to_read",
    "03_research/paper_notes",
    "03_research/literature_reviews",
    "03_research/research_ideas",
    "03_research/experiments",

    "04_data/raw",
    "04_data/interim",
    "04_data/processed",
    "04_data/external",

    "05_models/checkpoints",
    "05_models/embeddings",

    "06_src/nlp_bootcamp/data",
    "06_src/nlp_bootcamp/preprocessing",
    "06_src/nlp_bootcamp/features",
    "06_src/nlp_bootcamp/models",
    "06_src/nlp_bootcamp/evaluation",
    "06_src/nlp_bootcamp/retrieval",
    "06_src/nlp_bootcamp/apps",

    "07_notebooks",
    "08_tests",
    "09_docs/architecture",
    "09_docs/reports",
    "09_docs/presentations",
    "10_deployment",
    ".github/workflows",
]

# Add a folder for every study day, grouped by phase.
phase_ranges = [
    (1, 7, "phase_1_foundations"),
    (8, 13, "phase_2_classical_nlp"),
    (14, 19, "phase_3_machine_learning"),
    (20, 25, "phase_4_deep_learning"),
    (26, 31, "phase_5_transformers"),
    (32, 37, "phase_6_llms"),
    (38, 42, "phase_7_rag_and_deployment"),
    (43, 45, "phase_8_research_and_final_project"),
]

for start, end, phase in phase_ranges:
    for day in range(start, end + 1):
        base = f"01_learning_phases/{phase}/day_{day:02d}"
        for subfolder in [
            "notes", "notebooks", "src",
            "exercises", "outputs"
        ]:
            folders.append(f"{base}/{subfolder}")

def write_if_missing(path, content):
    """Create a starter file without overwriting existing work."""
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(DEFAULT_ROOT))
    args = parser.parse_args()

    root = Path(args.root).expanduser()

    for folder in folders:
        path = root / folder
        path.mkdir(parents=True, exist_ok=True)
        # Git tracks files, not empty folders.
        write_if_missing(path / ".gitkeep", "")

    write_if_missing(
        root / "README.md",
        """# 45-Day NLP & AI Bootcamp

My 45-day journey from Python beginner to practical NLP and AI development.

## Main areas
- Python and programming foundations
- Classical NLP and machine learning
- Deep learning and Transformers
- LLMs and retrieval-augmented generation
- Research, evaluation and deployment

## Daily routine
1. Learn concepts.
2. Complete guided coding.
3. Solve independent exercises.
4. Record research notes.
5. Update the daily journal.
6. Commit completed work to GitHub.
"""
    )

    write_if_missing(
        root / ".gitignore",
        """# Python
__pycache__/
*.py[cod]
.venv/
venv/
.env

# Data and model files
04_data/raw/*
!04_data/raw/.gitkeep
05_models/checkpoints/*
!05_models/checkpoints/.gitkeep
*.pt
*.pth
*.bin
*.safetensors

# Notebook and editor files
.ipynb_checkpoints/
.vscode/
.idea/
.DS_Store
Thumbs.db
"""
    )

    write_if_missing(
        root / "requirements.txt",
        """jupyter
numpy
pandas
matplotlib
scikit-learn
nltk
spacy
transformers
datasets
torch
sentence-transformers
streamlit
fastapi
uvicorn
pytest
"""
    )

    write_if_missing(
        root / "00_start_here/daily_journal/journal_template.md",
        """# Daily Learning Journal

## Day:
## Date:

### What I learned
-

### Code I wrote
-

### Errors I encountered and how I fixed them
-

### Research reading
-

### Questions I still have
-

### Tomorrow's goals
-
"""
    )

    write_if_missing(
        root / "03_research/paper_notes/paper_template.md",
        """# Research Paper Notes

## Paper title:
## Authors:
## Year:
## Link:

### Research question
### Method
### Dataset
### Main findings
### Strengths
### Limitations
### My questions
### Ideas for future work
"""
    )

    write_if_missing(
        root / "00_start_here/tracker/progress_tracker.csv",
        "Day,Date,Topic,Notebook,Exercises,Research Reading,Project Progress,Status,Notes\n"
    )

    write_if_missing(
        root / ".github/workflows/python-checks.yml",
        """name: Python checks

on:
  push:
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: python -m compileall 06_src
"""
    )

    print("\\nYour NLP bootcamp workspace is ready!")
    print(f"Location: {root.resolve()}")
    print(f"Folders created: {len(folders)}")
    print("Existing files were preserved.")

if __name__ == "__main__":
    main()
