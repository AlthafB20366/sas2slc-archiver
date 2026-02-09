import os
import shutil
import logging
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv


# ==============================
# Load Environment Variables
# ==============================
load_dotenv("../environment/.env")

BASE_PATH = Path(os.getenv("BASE_PATH"))
LOG_PATH = Path(os.getenv("LOG_PATH"))


# ==============================
# Setup Logging
# ==============================
LOG_PATH.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_PATH / "archive.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# ==============================
# Folder Configuration
# ==============================
folders_config = {
    "sas/original": "Original Archive",
    "sas/modified": "Modified Archive",
    "output/ca-output": "CA-Output Archive",
    "output/preprocessing-output": "PreProcessing-Output Archive",
    "output/llm-output": "LLM-Output Archive",
    "output/diffrence-report": "DiffrenceReport Archive"
}


# ==============================
# Create Dummy Folder Structure
# ==============================
def create_dummy_structure():
    print("Creating dummy folder structure...\n")

    for source, archive in folders_config.items():
        source_path = BASE_PATH / source
        archive_path = BASE_PATH / archive

        source_path.mkdir(parents=True, exist_ok=True)
        archive_path.mkdir(parents=True, exist_ok=True)

        # Create dummy files
        for i in range(3):
            dummy_file = source_path / f"dummy_file_{i+1}.txt"
            dummy_file.write_text(f"This is dummy file {i+1}")

    print("Dummy folders and files created.\n")


# ==============================
# Archive Files
# ==============================
def archive_files(source_folder: Path, archive_folder: Path):
    today_str = datetime.today().strftime("%Y-%m-%d")
    dated_archive_folder = archive_folder / today_str
    dated_archive_folder.mkdir(parents=True, exist_ok=True)

    for file in source_folder.iterdir():
        if file.is_file():
            destination = dated_archive_folder / file.name
            shutil.move(str(file), str(destination))
            logging.info(f"Moved {file.name} to {dated_archive_folder}")
            print(f"Moved: {file.name} → {dated_archive_folder}")


# ==============================
# Main Execution
# ==============================
def main():
    print("Starting SAS2SLC Archiver (Phase 1 Demo)...\n")

    # create_dummy_structure()

    for source, archive in folders_config.items():
        source_path = BASE_PATH / source
        archive_path = BASE_PATH / archive
        archive_files(source_path, archive_path)

    print("\nArchiving Completed Successfully.")
    logging.info("Archiving process completed successfully.")


if __name__ == "__main__":
    main()
