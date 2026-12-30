from pathlib import Path

# Current working directory
root = root = Path(__file__).resolve().parent

# Folders to create

folders = [
    "src/api",
    "src/core",
    "src/rag",
    "src/services",
    "data",
    "templates",
    "static",
    "uploads",
    "tests",
]



# Files to create
files = [
    "app/main.py",
    "ingest_sample_kb.py",
    "run.py",
    # ".env",
]


# Create folders
for folder in folders:
    (root / folder).mkdir(parents=True, exist_ok=True)


# Create files
for file in files:
    (root / file).touch(exist_ok=True)



print("Project structure created successfully.")