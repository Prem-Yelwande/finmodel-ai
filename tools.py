from pathlib import Path
from typing import Dict

import pandas as pd
from langchain_community.document_loaders import Docx2txtLoader, PyPDFLoader
from langchain_core.tools import tool


def _require_existing_file(file_path: str) -> Path:
    """Return a real file path, or raise a clear error before a loader fails."""
    if not file_path or not str(file_path).strip():
        raise ValueError("file_path must be a non-empty path")
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {file_path}. Please check the path and try again.")
    return path


@tool
def file_type_detector(file_path: str) -> Dict[str, str]:
    """
    Detect the uploaded file type and return the extraction tool that should be used for processing it.
    Returns a dict with status, and either next_tool or an error message.
    """
    if not file_path or not str(file_path).strip():
        return {
            "status": "error",
            "message": "file_path must be a non-empty path",
        }

    path = Path(file_path)

    if not path.is_file():
        return {
            "status": "error",
            "message": f"File not found: {file_path}. Please verify the file exists and the path is correct.",
        }

    extension = path.suffix.lower()

    tool_mapping = {
        ".pdf": "pdf_extractor",
        ".docx": "docx_extractor",
        ".csv": "csv_extractor",
        ".xlsx": "excel_extractor",
        ".xls": "excel_extractor",
    }

    if extension not in tool_mapping:
        supported = ", ".join(sorted(tool_mapping.keys()))
        return {
            "status": "error",
            "file_type": extension or "(none)",
            "message": f"Unsupported file type '{extension}'. Supported types: {supported}. Please convert the file or upload a supported format.",
        }

    return {
        "status": "success",
        "file_name": path.name,
        "file_type": extension,
        "next_tool": tool_mapping[extension],
    }


@tool
def pdf_extractor(file_path: str) -> str:
    """Extract text from a PDF file. Returns empty-indicator string if no text is found."""
    path = _require_existing_file(file_path)
    documents = PyPDFLoader(str(path)).load()
    text = "\n".join(document.page_content for document in documents).strip()
    return text or "No extractable text found in PDF. The file may be image-based or encrypted."


@tool
def excel_extractor(file_path: str) -> str:
    """Extract data from an Excel file. Includes all sheets."""
    path = _require_existing_file(file_path)
    excel_file = pd.ExcelFile(path)
    parts = []

    for sheet_name in excel_file.sheet_names:
        dataframe = pd.read_excel(path, sheet_name=sheet_name)
        parts.append(f"\n--- Sheet: {sheet_name} ---\n{dataframe.to_string(index=False)}")

    return "\n".join(parts).strip() or "Workbook has no readable sheets."


@tool
def docx_extractor(file_path: str) -> str:
    """Extract text from a DOCX file."""
    path = _require_existing_file(file_path)
    documents = Docx2txtLoader(str(path)).load()
    text = "\n".join(document.page_content for document in documents).strip()
    return text or "No extractable text found in DOCX."


@tool
def csv_extractor(file_path: str) -> str:
    """Extract data from a CSV file. Handles common encoding issues gracefully."""
    path = _require_existing_file(file_path)
    try:
        dataframe = pd.read_csv(path, encoding="utf-8")
    except UnicodeDecodeError:
        # Fallback for files with different encodings (common in older exports)
        dataframe = pd.read_csv(path, encoding="latin-1")
    if dataframe.empty:
        return "CSV file has no rows."
    return dataframe.to_string(index=False)
