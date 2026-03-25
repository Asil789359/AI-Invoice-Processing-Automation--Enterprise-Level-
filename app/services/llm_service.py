from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from app.core.config import settings
from typing import Dict, Any

class LLMService:
    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=settings.OPENAI_API_KEY,
            model="gpt-4o-mini",
            temperature=0
        )

    def extract_invoice_data(self, ocr_text: str, tables: list) -> Dict[str, Any]:
        prompt = PromptTemplate(
            input_variables=["text", "tables"],
            template="""Extract invoice data from this OCR text and tables:
Text: {text}
Tables: {tables}

Return JSON: {{"vendor": {{"name": str, "tax_id": str}},
 "invoice_date": "YYYY-MM-DD",
 "due_date": "YYYY-MM-DD",
 "total_amount": float,
 "line
