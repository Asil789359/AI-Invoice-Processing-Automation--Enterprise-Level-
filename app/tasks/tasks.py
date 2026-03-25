from celery import shared_task
from app.services.ocr_service import ocr_service
from app.services.llm_service import LLMService
from app.services.validator import validator
from app.crud.invoice import invoice
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from pathlib import Path

@shared_task
def process_invoice_task(invoice_id: int, tenant_id: int, file_path: str):
    db = SessionLocal()
    try:
        # OCR
        if file_path.lower().endswith('.pdf'):
            ocr_data
