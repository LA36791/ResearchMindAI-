import os
from pathlib import Path


def ensure_directory(directory: str):
    """
    Create a directory if it does not already exist.
    """
    Path(directory).mkdir(parents=True, exist_ok=True)


def get_pdf_files(data_directory: str):
    """
    Return a list of PDF file paths from the given directory.
    """
    pdf_files = []

    if not os.path.exists(data_directory):
        return pdf_files

    for file in os.listdir(data_directory):
        if file.lower().endswith(".pdf"):
            pdf_files.append(os.path.join(data_directory, file))

    return pdf_files