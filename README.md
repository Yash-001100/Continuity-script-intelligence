# Continuity Script Intelligence API

AI-powered screenplay parsing and continuity extraction for film production.

## Overview

This project is part of the **VERSE (Visual & Explainable Reasoning for Semantic Evolution)** system.

The goal is to convert unstructured screenplay documents into structured continuity data that can be used by downstream AI components for continuity detection.

Pipeline:

Script
→ Text Extraction
→ Scene Splitting
→ Structured Scene Data
→ IBM Granite Integration (In Progress)
→ Continuity Reasoning Engine

---

## Current Status

### ✅ Completed

- FastAPI project setup
- Script upload API
- PDF text extraction (PyMuPDF)
- DOCX text extraction (python-docx)
- Plain text support
- Scene splitting using screenplay headings (`INT.`, `EXT.`, `INT./EXT.`)
- Tested successfully on a sample screenplay
- Detected **18 scenes** from the sample screenplay
- OpenAPI (Swagger UI) documentation
- Basic project structure

### 🚧 In Progress

- IBM Granite 4.1 integration
- Structured screenplay parsing
- Character extraction
- Prop extraction
- Costume extraction
- Character position & movement detection
- Object/hand usage extraction
- Lighting extraction
- Continuity note generation

### 📋 Planned

- Scene metadata extraction
- JSON schema validation using Pydantic
- `GET /scene/{id}`
- `GET /continuity-data`
- Continuity knowledge graph integration
- Integration with Vision and Reasoning modules

---

## Current API Endpoints

### GET /

Returns API status.

### POST /upload-script

Uploads screenplay files.

Supported formats:

- PDF
- DOCX
- TXT

### POST /parse-script

Extracts text and splits screenplay into scenes.

---

## Example Workflow

```
Upload Script
        │
        ▼
Extract Text
        │
        ▼
Split Into Scenes
        │
        ▼
IBM Granite (In Progress)
        │
        ▼
Structured JSON
        │
        ▼
Continuity Engine
```

---

## Technologies

- Python
- FastAPI
- PyMuPDF
- python-docx
- Pydantic
- IBM Granite 4.1 (Planned Integration)

---

## Project Structure

```
continuity-script-intelligence/
│
├── app/
│   ├── main.py
│   ├── parser.py
│   └── scene_splitter.py
│
├── uploads/
├── requirements.txt
└── README.md
```

---

## Project Progress

| Feature | Status |
|----------|--------|
| FastAPI Setup | ✅ |
| File Upload | ✅ |
| PDF Parsing | ✅ |
| DOCX Parsing | ✅ |
| Scene Splitting | ✅ |
| Swagger API | ✅ |
| IBM Granite Integration | 🚧 |
| Structured JSON Extraction | 🚧 |
| Continuity Detection | ⏳ |

---

## Author

**Mohd Arslaan Ayub**

Script Intelligence Engineer

Developing AI-powered screenplay parsing and structured continuity extraction for film production workflows.