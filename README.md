# Continuity Script Intelligence API

AI-powered screenplay and production document intelligence system for film continuity workflows.

Part of the **VERSE (Visual & Explainable Reasoning for Semantic Evolution)** ecosystem.

> Every story lives in its own VERSE.

---

# Overview

Continuity Script Intelligence API converts unstructured filmmaking documents into structured data for AI-powered continuity analysis.

The system processes:

- Screenplays
- Call sheets
- Production documents

and extracts information required for continuity reasoning.

The objective is to help production teams maintain consistency across:

- Characters
- Props
- Costumes
- Locations
- Scene progression
- Object interactions
- Production schedules

---

# Problem Statement

Film production involves managing large amounts of unstructured information across scripts, call sheets, and production documents.

Maintaining continuity manually requires tracking:

- Character appearances
- Wardrobe changes
- Prop usage
- Scene order
- Locations
- Movements
- Production schedules

This project builds an AI-powered document intelligence layer that transforms raw production documents into structured continuity data.

---

# System Pipeline

```
                Screenplay / Call Sheet
                         |
                         |
                         ▼
              Document Upload API
                         |
                         |
                         ▼
          PDF / DOCX / TXT Extraction
                         |
                         |
                         ▼
          Scene & Call Sheet Processing
                         |
                         |
                         ▼
              Structured JSON Output
                         |
                         |
                         ▼
          IBM Granite 4.1 Integration
                 (In Progress)
                         |
                         |
                         ▼
          Continuity Reasoning Engine
```

---

# Features

## Screenplay Intelligence

✅ Upload screenplay documents

Supported formats:

- PDF
- DOCX
- TXT


Capabilities:

- Extract screenplay text
- Split screenplay into scenes
- Detect screenplay headings:
  - INT.
  - EXT.
  - INT./EXT.


Example:

```
INT. KITCHEN - NIGHT

Sarah enters the room.

EXT. STREET - DAY

John walks outside.
```

is converted into structured scenes.

---

## Call Sheet Intelligence

The system supports production call sheet documents.

Supported formats:

- PDF
- DOCX
- TXT


Capabilities:

- Upload call sheets
- Extract document content
- Extract table information
- Parse production metadata


Extracted information:

- Production name
- Date
- Director
- Location
- Shooting time
- Scenes
- Cast
- Crew

---

# Current Implementation Status

## ✅ Completed

### Backend

- FastAPI application setup
- REST API architecture
- Swagger/OpenAPI documentation


### Document Processing

- PDF extraction using PyMuPDF
- DOCX extraction using python-docx
- TXT file extraction
- DOCX table extraction
- Document preprocessing


### Script Processing

- Script upload API
- Scene splitting engine
- Tested with sample screenplay
- Successfully detected 18 scenes


### Call Sheet Processing

- Call sheet upload and parsing
- Structured call sheet response
- Separate storage management


### Project Organization

- Modular FastAPI structure
- Upload directory separation
- Extracted document management
- GitHub repository setup

---

# Development Status

## 🚧 In Progress

## IBM Granite 4.1 Integration

IBM Granite will be integrated for advanced semantic extraction.

Planned extraction:

### Scene Intelligence

- Scene ID
- Scene heading
- Location
- Time
- Characters present


### Character Intelligence

- Character identity
- Appearance tracking
- Position
- Movement
- Actions


### Object Intelligence

- Props
- Object interaction
- Hand usage:
  - Left hand
  - Right hand


### Visual Continuity

- Costumes
- Lighting
- Environment
- Continuity notes

---

# Planned Features

## Structured Data Layer

- Pydantic JSON schemas
- Scene database storage
- Validation layer


## API Expansion

Planned endpoints:

```
GET /scene/{id}

GET /continuity-data
```

---

## AI Reasoning Layer

Future integration:

- Continuity knowledge graph
- Vision models
- Reasoning modules
- Automated continuity checking

---

# API Documentation

Swagger UI:

```
http://127.0.0.1:8000/docs
```

OpenAPI:

```
http://127.0.0.1:8000/openapi.json
```

---

# API Endpoints

## GET /

Returns API status.


Example response:

```json
{
  "status": "running",
  "message": "ContinuityAI Script Intelligence API"
}
```

---

# POST /upload-script

Uploads screenplay files.

Supported formats:

```
PDF
DOCX
TXT
```

Example:

```
POST /upload-script
```

Response:

```json
{
  "message": "Script uploaded successfully",
  "filename": "screenplay.pdf",
  "path": "uploads/scripts/screenplay.pdf"
}
```

---

# POST /parse-script

Extracts screenplay content and generates scenes.


Pipeline:

```
Script Upload

      |

Text Extraction

      |

Scene Splitting

      |

Structured Scene Data
```

Example response:

```json
{
  "filename": "screenplay.pdf",
  "scene_count": 18,
  "first_scene": "INT. ROOM - NIGHT"
}
```

---

# POST /parse-call-sheet

Processes production call sheets.


Pipeline:

```
Call Sheet Upload

        |

Document Extraction

        |

Table Processing

        |

Structured Call Sheet JSON
```


Example:

```json
{
  "filename": "call_sheet.docx",
  "call_sheet": {
    "date": "",
    "production": "",
    "director": "",
    "location": "",
    "scenes": [],
    "cast": [],
    "crew": [],
    "shooting_time": ""
  }
}
```

---

# Project Structure

```
continuity-script-intelligence/

│
├── app/
│
│   ├── main.py
│   │       FastAPI routes
│
│   ├── parser.py
│   │       Document extraction engine
│
│   ├── scene_splitter.py
│   │       Screenplay scene detection
│
│   ├── call_sheet.py
│           Call sheet parser
│
│
├── uploads/
│
│   ├── scripts/
│   │
│   └── call_sheets/
│
│
├── extracted/
│
│   ├── scripts/
│   │
│   └── call_sheets/
│
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

---

# Technologies Used

## Backend

- Python
- FastAPI
- Uvicorn


## Document Processing

- PyMuPDF
- python-docx


## Data Layer

- Pydantic


## AI Integration

- IBM Granite 4.1
  - Semantic extraction
  - Structured reasoning
  - Continuity intelligence

---

# Environment Setup

Clone repository:

```bash
git clone <repository-url>
```

Navigate:

```bash
cd continuity-script-intelligence
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate:

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run API:

```bash
uvicorn app.main:app --reload
```

---

# Testing

Open:

```
http://127.0.0.1:8000/docs
```

Test:

- Script upload
- Script parsing
- Call sheet parsing

---

# Progress Tracker

| Component | Status |
|---|---|
| FastAPI Backend | ✅ |
| Script Upload | ✅ |
| Call Sheet Upload | ✅ |
| PDF Extraction | ✅ |
| DOCX Extraction | ✅ |
| DOCX Table Extraction | ✅ |
| TXT Extraction | ✅ |
| Scene Splitting | ✅ |
| Swagger Documentation | ✅ |
| Structured Scene JSON | 🚧 |
| Call Sheet Intelligence | 🚧 |
| IBM Granite 4.1 Integration | 🚧 |
| Continuity Reasoning Engine | ⏳ |

---

# Future Vision

Continuity Script Intelligence aims to become an AI production assistant capable of understanding film narratives and production workflows.

Future capabilities:

- Automatic continuity checking
- Scene consistency analysis
- Character state tracking
- Prop tracking
- Costume continuity monitoring
- Production intelligence automation

---

# Author

**Mohd Arslaan Ayub**

**Script Intelligence Engineer**

Building AI-powered screenplay understanding and structured continuity extraction systems for intelligent film production workflows.
