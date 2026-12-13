%pip install -q -U kaggle kagglehub

import os
import json
import subprocess
from pathlib import Path

# ============ CONFIG ============

KAGGLE_TOKEN = ""

SOURCE = "risalat/g26-final-vqa-lora"
DESTINATION = "sanjidh090/g26-final-vqa-lora"

# ================================

assert KAGGLE_TOKEN.startswith("KGAT_")
os.environ["KAGGLE_API_TOKEN"] = KAGGLE_TOKEN.strip()

import kagglehub
import pandas as pd

# 1. Authenticate
username = kagglehub.whoami(verbose=False)["username"]
print("Authenticated:", username)

assert username.lower() == "sanjidh090"

# 2. Download
print("\nDownloading source dataset...")

DATA = Path(kagglehub.dataset_download(
    SOURCE,
    output_dir="/content/vqa_lora_mirror"
))

# 3. Verify

# 4. Metadata
metadata = {
    "title": "Bangla Final Lora model",
    "id": DESTINATION,
    "licenses": [{"name": "unknown"}],
    "description": "Private training copy of " + SOURCE
}

(ROOT / "dataset-metadata.json").write_text(
    json.dumps(metadata, indent=2)
)

# 5. Upload privately
print("\nUploading to your Kaggle account...")

subprocess.check_call([
    "kaggle", "datasets", "create",
    "-p", str(ROOT),
    "-r", "zip",
    "-t"
])

print("\nUPLOAD SUBMITTED:", DESTINATION)

# 6. Check status
subprocess.run([
    "kaggle", "datasets", "status", DESTINATION
])
