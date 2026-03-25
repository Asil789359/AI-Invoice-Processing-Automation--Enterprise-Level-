"""
Schemas package.
"""
</create_file>

<create_file>
<path>app/schemas/invoice.py</path>
<content>from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from typing_extensions import Annotated

class LineItemBase(BaseModel):
    description: str
    quantity: float
    unit_price: float
    total: Optional[float] = None

class LineItemCreate(LineItemBase):
    pass

class LineItem(LineItemBase):
    id: int

    class Config:
        from_attributes = True

class VendorBase(BaseModel):
    name: str
    tax_id: Optional[str] = None

class VendorCreate(VendorBase):
    pass

class Vendor(VendorBase):
    id: int
    invoices: List['Invoice'] = []

    class Config:
        from_attributes = True

class InvoiceBase(BaseModel):
    vendor_id: int
    invoice_date: Optional[datetime] = None
    due_date: Optional[datetime] = None
    total_amount: float
    currency: str = "USD"
    file_path: str
    extracted_data: Optional[dict] = None
    tenant_id: int

class InvoiceCreate(InvoiceBase):
    line_items: List[LineItemCreate]

class InvoiceUpdate(BaseModel):
    vendor_id: Optional[int]
    total_amount: Optional[float]
    # etc.

class Invoice(InvoiceBase):
    id: int
    tenant_id: int
    line_items: List[LineItem] = []
    vendor: Vendor

    class Config:
        from_attributes = True
