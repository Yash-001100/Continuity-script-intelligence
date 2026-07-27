# VERSE — Continuity Script Intelligence

> *Every story lives in its own VERSE.*

AI-powered screenplay and production document intelligence system for film continuity workflows.

Part of the **VERSE (Visual & Explainable Reasoning for Semantic Evolution)** ecosystem.

---

## Overview

**Continuity Script Intelligence** converts unstructured filmmaking documents into structured, validated JSON data for AI-powered continuity analysis.

The system processes:

- Screenplays (PDF, DOCX, TXT)
- Production call sheets (PDF, DOCX, TXT)

and extracts scene-level continuity intelligence required for professional film production, including character tracking, prop logging, wardrobe monitoring, lighting description, and continuity risk flagging.

---

## Problem Statement

Film production involves managing enormous volumes of unstructured information across scripts, call sheets, and production documents. Maintaining continuity manually requires tracking:

| Domain | Examples |
|---|---|
| Characters | Identity, costume, position, movement, emotional state |
| Props | Object name, hand usage, physical condition, owner |
| Lighting | Source, mood, time of day |
| Scene order | INT/EXT headings, locations, shoot time |
| Production | Director, crew, cast, schedule |

A single continuity error — a coffee cup appearing and disappearing between cuts — costs productions significant time and money in reshoots.

VERSE automates the first layer of this intelligence using IBM Granite 4.1 on watsonx.ai.

---

## VERSE Architecture Pipeline

```
┌─────────────────────────────────────────┐
│     Screenplay / Call Sheet Upload      │
│         PDF  •  DOCX  •  TXT           │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│          FastAPI Upload Layer           │
│   Extension validation • Disk storage   │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│        Document Extraction Engine       │
│  PyMuPDF (PDF)  • python-docx (DOCX)   │
│      Text normalisation & cleaning      │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│          Scene Splitting Engine         │
│  Regex-based INT. / EXT. / INT./EXT.   │
│     scene heading detection & split     │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│      IBM Granite 4.1 on watsonx.ai      │
│                                         │
│  ┌─────────────────────────────────┐    │
│  │   IAM Token Manager             │    │
│  │   Auto-refresh • Thread-safe    │    │
│  └────────────────┬────────────────┘    │
│                   │                     │
│  ┌────────────────▼────────────────┐    │
│  │   Prompt Engineering Layer      │    │
│  │   System prompt • Scene text    │    │
│  └────────────────┬────────────────┘    │
│                   │                     │
│  ┌────────────────▼────────────────┐    │
│  │   Generation API                │    │
│  │   Greedy decoding • Retry (3×)  │    │
│  └────────────────┬────────────────┘    │
│                   │                     │
│  ┌────────────────▼────────────────┐    │
│  │   JSON Extraction & Validation  │    │
│  │   Strip fences • Pydantic v2    │    │
│  └─────────────────────────────────┘    │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│     Structured Continuity JSON Output   │
│  SceneContinuity • Characters • Props   │
│   Lighting • Continuity Notes           │
└─────────────────────────────────────────┘
```

---

## Features

### Document Intelligence

| Format | Text Extraction | Table Extraction |
|---|---|---|
| PDF | ✅ PyMuPDF | ✅ find_tables() |
| DOCX | ✅ python-docx paragraphs | ✅ Table rows |
| TXT | ✅ UTF-8 read | — |

### Screenplay Processing

- Upload and persist screenplay files
- Extract and clean raw text (collapse whitespace, strip page-break artifacts)
- Split screenplay into scenes by `INT.` / `EXT.` / `INT./EXT.` slug lines
- Parse scene metadata: location, sub-location, time of day

### Continuity Extraction (IBM Granite)

Per-scene structured extraction:

| Category | Fields |
|---|---|
| **Characters** | Name, costume, position, movement, emotional state |
| **Props** | Name, hand usage (left/right/both/none), condition, owner |
| **Lighting** | Description, source, mood, time of day |
| **Continuity Notes** | Concern, severity (LOW/MEDIUM/HIGH), category, affected characters |

### Production Reliability

- **IAM token caching** with automatic refresh 5 minutes before expiry
- **Per-scene error isolation** — one bad scene does not abort the full analysis
- **Retry adapter** on the HTTP session (3 attempts, exponential back-off, covers 429/5xx)
- **Pydantic v2 validation** on every model field entering or leaving the API
- **HTTP-aware error handling** throughout (`HTTPException` with correct status codes)
- **Extension allowlist** — only `.pdf`, `.docx`, `.txt` accepted

### Call Sheet Intelligence

Extracts from raw call sheet documents:

- Production name, date, director
- Location and shooting time
- Scene numbers scheduled
- Cast and crew lists

---

## Project Structure

```text
continuity-script-intelligence/
│
├── app/
│   ├── __init__.py          # Package initialization
│   ├── _version.py          # Project version
│   ├── main.py              # FastAPI application
│   ├── api.py               # REST API endpoints
│   ├── schema.py            # Pydantic v2 models
│   ├── granite.py           # Local IBM Granite 4.1 integration layer
│   ├── utils.py             # File I/O and text preprocessing
│   ├── parser.py            # PDF / DOCX / TXT extraction engine
│   ├── scene_splitter.py    # Screenplay scene splitting
│   ├── call_sheet.py        # Call sheet metadata parser
│   └── schemas.py           # Legacy Pydantic models (preserved)
│
├── uploads/
│   ├── scripts/             # Uploaded screenplay files
│   └── call_sheets/         # Uploaded call sheet files
│
├── extracted/
│   ├── scripts/             # Extracted screenplay text
│   └── call_sheets/         # Extracted call sheet text
│
├── .env                     # Local configuration (not committed)
├── .env.example             # Environment variable template
├── requirements.txt         # Python dependencies
├── .gitignore
└── README.md
```

---

## API Endpoints

All structured endpoints are available under the `/api/v1` prefix.  
Legacy endpoints from `main.py` remain on their original paths for backwards compatibility.

### GET /api/v1/health

Liveness probe. Returns API version and Granite configuration status.

```json
{
  "status": "ok",
  "version": "1.0.0",
  "granite_configured": true
}
```

---

### POST /api/v1/upload-script

Upload a screenplay file (PDF, DOCX, TXT) to disk without triggering analysis.

**Request:** `multipart/form-data` — field `file`

**Response:**
```json
{
  "message": "Script uploaded successfully.",
  "filename": "screenplay.pdf",
  "path": "uploads/scripts/screenplay.pdf"
}
```

---

### POST /api/v1/parse-script

Upload → extract text → split into scenes. No AI analysis.

**Response:**
```json
{
  "filename": "screenplay.pdf",
  "scene_count": 18,
  "extracted_text_path": "extracted/scripts/screenplay.pdf.txt",
  "first_scene_preview": "INT. KITCHEN - NIGHT\n\nSarah enters..."
}
```

---

### POST /api/v1/analyse-script

**Full pipeline:** upload → extract → split → IBM Granite analysis per scene.  
Returns a `SceneContinuity` object for every scene in the screenplay.

> Requires `IBM_API_KEY` and `IBM_PROJECT_ID` to be set.

**Response:**
```json
{
  "filename": "screenplay.pdf",
  "scene_count": 18,
  "scenes": [
    {
      "metadata": {
        "scene_id": "SCENE_001",
        "heading": "INT. SARAH'S APARTMENT - KITCHEN - NIGHT",
        "interior_exterior": "INT.",
        "location": "SARAH'S APARTMENT",
        "sub_location": "KITCHEN",
        "time": "NIGHT"
      },
      "characters": [
        {
          "name": "SARAH",
          "costume": "white blouse, jeans",
          "position": "standing at the counter",
          "movement": "pours coffee into mug",
          "emotional_state": "anxious"
        }
      ],
      "props": [
        {
          "name": "coffee mug",
          "hand_usage": "right",
          "state": "full",
          "owner": "SARAH"
        },
        {
          "name": "coffee pot",
          "hand_usage": "left",
          "state": "half full",
          "owner": "SARAH"
        }
      ],
      "lighting": {
        "description": "warm practical lighting from overhead fixture",
        "source": "practical lamp",
        "mood": "tense",
        "time_of_day": "NIGHT"
      },
      "continuity_notes": [
        {
          "note": "Coffee mug transferred from right hand to table between action lines — verify shot order",
          "severity": "MEDIUM",
          "category": "PROP",
          "affected_characters": ["SARAH"]
        }
      ]
    }
  ],
  "errors": []
}
```

---

### POST /api/v1/analyse-scene

Analyse a **single scene** passed as raw text in the request body.  
Useful for incremental or streaming workflows.

**Request body:**
```json
{
  "scene_text": "INT. OFFICE - DAY\n\nJohn picks up the phone with his left hand...",
  "scene_id": "SCENE_005"
}
```

**Response:** A single `SceneContinuity` object (same schema as above).

---

### POST /api/v1/parse-call-sheet

Upload a call sheet → extract → parse production metadata.

**Response:**
```json
{
  "filename": "call_sheet.pdf",
  "uploaded_path": "uploads/call_sheets/call_sheet.pdf",
  "extracted_path": "extracted/call_sheets/call_sheet.pdf.txt",
  "call_sheet": {
    "date": "2026-07-23",
    "production": "VERSE: Season One",
    "director": "Jane Doe",
    "location": "Studio 4, Mumbai",
    "shooting_time": "07:00",
    "scenes": ["1", "2A", "3"],
    "cast": ["SARAH - Actor Name", "JOHN - Actor Name"],
    "crew": ["Director of Photography", "Script Supervisor"]
  }
}
```

---

### Legacy Endpoints (main.py)

| Method | Path | Description |
|---|---|---|
| GET | `/` | Root health check |
| POST | `/upload-script` | Upload screenplay (legacy) |
| POST | `/parse-script` | Parse screenplay (legacy) |
| POST | `/parse-call-sheet` | Parse call sheet (legacy) |

---

## Local IBM Granite 4.1 integration layer
### Overview

The `GraniteClient` class in `app/granite.py` manages communication with a locally hosted IBM Granite 4.1 model through an OpenAI-compatible API.

```
Screenplay Scene
        │
        ▼
Prompt Construction
        │
        ▼
Local Granite 4.1 Server
(OpenAI-Compatible API)
        │
        ▼
Structured JSON Response
        │
        ▼
Pydantic Validation
        │
        ▼
SceneContinuity Object
```

The client is responsible for:

- Constructing prompts for screenplay continuity analysis.
- Sending inference requests to a locally hosted IBM Granite 4.1 model.
- Parsing the model's JSON response.
- Validating the output using Pydantic models.
- Returning structured continuity data to the API layer.

### Prompt Engineering

The system uses a structured system prompt that instructs Granite to:
1. Act as a professional script supervisor
2. Extract **only** information explicitly present in the scene
3. Return a strict JSON schema with no markdown wrapping
4. Flag continuity concerns with severity levels

### Token Management

| Feature | Detail |
|---|---|
| Token endpoint | `https://iam.cloud.ibm.com/identity/token` |
| Refresh strategy | Proactive — refreshes 5 min before expiry |
| Thread safety | `threading.Lock` on token reads/writes |
| Failure mode | `RuntimeError` surfaced as HTTP 503 |

### Retry Policy

| Setting | Value |
|---|---|
| Total retries | 3 |
| Backoff factor | 0.8s |
| Retried status codes | 429, 500, 502, 503, 504 |
| Per-scene isolation | Failures captured as `HIGH` severity continuity note |

---

## Pydantic Schemas

### SceneContinuity (core output model)

```python
class SceneContinuity(BaseModel):
    metadata:           SceneMetadata
    characters:         List[Character]
    props:              List[Prop]
    lighting:           Optional[Lighting]
    continuity_notes:   List[ContinuityNote]
```

### ContinuityNote severity levels

| Level | Meaning |
|---|---|
| `LOW` | Informational, low production risk |
| `MEDIUM` | Potential continuity issue, flag for supervisor review |
| `HIGH` | Definite continuity risk, requires immediate attention |

---

Environment Variables
## Environment Variables

Create a `.env` file in the project root:

```env
# Local IBM Granite Configuration
GRANITE_BASE_URL=http://localhost:8000/v1
GRANITE_MODEL=ibm-granite/granite-4.1
```

| Variable | Required | Default | Description |
|---|---|---|---|
| `GRANITE_BASE_URL` | ✅ | `http://localhost:8000/v1` | OpenAI-compatible API endpoint for the local Granite server |
| `GRANITE_MODEL` | ✅ | `ibm-granite/granite-4.1` | Granite model identifier served locally |

> **Note:** No IBM Cloud account, API keys, or watsonx.ai credentials are required. The application communicates directly with a locally hosted IBM Granite model.
Installation
## Installation

### Prerequisites

- Python 3.11+
- IBM Granite 4.1 running locally through an OpenAI-compatible inference server (e.g. vLLM)

### Steps

**1. Clone the repository**

```bash
git clone https://github.com/ayubarslaan/Continuity-script-intelligence.git
cd continuity-script-intelligence
```

**2. Create and activate a virtual environment**

```bash
# Create
python -m venv .venv

# Activate — Windows
.venv\Scripts\activate

# Activate — macOS / Linux
source .venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

```bash
# Copy the example template
copy .env.example .env       # Windows
cp .env.example .env         # macOS / Linux

# Update GRANITE_BASE_URL and GRANITE_MODEL if required
```

**5. Start the local Granite server**

```bash
python -m vllm.entrypoints.openai.api_server \
  --model ibm-granite/granite-4.1
```

**6. Run the API**

```bash
uvicorn app.main:app --reload
```

**7. Open the interactive API documentation**

```
http://127.0.0.1:8000/docs
```
Dependencies

Replace the last row with:

Package	Version	Purpose
openai	—	OpenAI-compatible client for local Granite inference

Remove:

requests — HTTP client for watsonx.ai
Current Implementation Status
## Current Implementation Status

| Component | Status |
|---|---|
| FastAPI application | ✅ Complete |
| PDF / DOCX / TXT extraction | ✅ Complete |
| Table extraction (PDF + DOCX) | ✅ Complete |
| Text normalisation & cleaning | ✅ Complete |
| Scene splitting engine | ✅ Complete |
| Pydantic v2 schema layer | ✅ Complete |
| Local IBM Granite 4.1 integration | ✅ Complete |
| Structured JSON validation | ✅ Complete |
| Per-scene error isolation | ✅ Complete |
| Call sheet parser | ✅ Complete |
| Swagger / OpenAPI documentation | ✅ Auto-generated |
| Environment-based configuration | ✅ Complete |
| `.gitignore` hardening | ✅ Complete |
Roadmap

Keep it simple and aligned with your current scope:

## Roadmap

| Feature | Status |
|---|---|
| `GET /api/v1/scene/{id}` | ⏳ Planned |
| `GET /api/v1/continuity-data` | ⏳ Planned |
| Scene database (SQLite / PostgreSQL) | ⏳ Planned |
| Cross-scene continuity analysis | ⏳ Planned |
| Automated continuity reporting | ⏳ Planned |
| Production dashboard | ⏳ Planned |
Author
## Author

**Mohd Arslaan Ayub**

AI Engineer | Script Intelligence

Developer of the Continuity Script Intelligence module, focused on screenplay parsing, structured continuity extraction, and local IBM Granite 4.1 integration for AI-assisted film production workflows.

Part of the **VERSE** ecosystem — Visual & Explainable Reasoning for Semantic Evolution.
