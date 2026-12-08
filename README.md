# IT Smart Assistant
Bilingual Arabic/English study assistant for IT students.

## Features
- Upload PDF lecture notes
- Extract text with page numbers
- Search within the PDF
- Lightweight extractive summary
- Review prompts
- Phone and desktop friendly web interface

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

Note: This prototype extracts selectable PDF text. Scanned image-only PDFs require OCR, which is not included. Summaries are extractive and do not use a paid AI API.
