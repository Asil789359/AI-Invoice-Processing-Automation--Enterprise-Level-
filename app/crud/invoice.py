from sqlalchemy.orm import Session
from sqlalchemy import and_
from app.models.invoice import Invoice
from app.schemas.invoice import InvoiceCreate, InvoiceUpdate
from app.crud.base import CRUDBase

class CRUDInvoice(CRUDBase[Invoice, InvoiceCreate, InvoiceUpdate]):
    def get_by_id(self, db: Session, *, id: int, tenant_id: int):
        return db.query(Invoice).filter(Invoice.id == id, Invoice.tenant_id == tenant_id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100, tenant_id: int):
        return db.query(Invoice).filter(Invoice.tenant_id == tenant_id).offset(skip).limit(limit).all()

invoice = CRUDInvoice(Invoice)
