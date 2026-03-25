from typing import Dict, Any, List
from datetime import datetime
import re

class InvoiceValidator:
    @staticmethod
    def validate_extraction(data: Dict[str, Any]) -> Dict[str, Any]:
        errors = []
        # Total matches line items sum
        if 'line_items' in data and 'total_amount' in data:
            calculated_total = sum(item.get('total', 0) for item in data['line_items'])
            if abs(calculated_total - data['total_amount']) > 0.01:
                errors.append("Total mismatch")
        # Date format
        if 'invoice_date' in data:
            if not re.match(r'\d{4}-\d{2}-\d{2}', data['invoice_date']):
                errors.append("Invalid invoice date")
        # Positive amounts
        if 'total_amount' in data and data['total_amount'] <= 0:
            errors.append("Negative total")
        return {"valid": not errors, "errors": errors}

validator = InvoiceValidator()
