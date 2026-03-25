import easyocr
import pdfplumber
from typing import Dict, List, Any
from pathlib import Path
import json

class OCRService:
    def __init__(self):
        self.reader = easyocr.Reader(['en'])

    def extract_from_pdf(self, file_path: str) -> Dict[str, Any]:
        """Extract text and tables from PDF."""
        with pdfplumber.open(file_path) as pdf:
            text = ''
            tables = []
            for page in pdf.pages:
                text += page.extract_text() or ''
                table = page.extract_tables()
                if table:
                    tables.extend(table)
        # OCR fallback for scanned
        if not text.strip():
            result = self.reader.readtext(file_path)
            text = ' '.join([detection[1] for detection in result])
        return {"text": text, "tables": tables}

    def extract_from_image(self, file_path: str) -> Dict[str, Any]:
        result = self.reader.readtext(file_path)
        text = ' '.join([detection[1] for detection in result])
        return {"text": text}

ocr_service = OCRService()
