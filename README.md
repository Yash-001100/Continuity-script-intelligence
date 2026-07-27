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

Powered by a **local IBM Granite 4.1** inference server running through an OpenAI-compatible API interface (such as vLLM or Ollama), VERSE provides complete privacy, zero cloud API costs, and high-performance local AI inference.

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

VERSE automates the first layer of this intelligence using a local deployment of IBM Granite 4.1.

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
│       Local IBM Granite 4.1 Server      │
│     (vLLM / Ollama OpenAI API Server)   │
│                                         │
│  ┌─────────────────────────────────┐    │
│  │   OpenAI Python SDK Integration │    │
│  │   Configurable Base URL & Model │    │
│  └────────────────┬────────────────┘    │
│                   │                     │
│  ┌────────────────▼────────────────┐    │
│  │   Prompt Engineering Layer      │    │
│  │   System prompt • Scene text    │    │
│  └────────────────┬────────────────┘    │
│                   │                     │
│  ┌────────────────▼────────────────┐    │
│  │   Chat Completions API          │    │
│  │   Temperature 0.0 • Local LLM   │    │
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

### Continuity Extraction (Local IBM Granite 4.1)

Per-scene structured extraction:

| Category | Fields |
|---|---|
| **Characters** | Name, costume, position, movement, emotional state |
| **Props** | Name, hand usage (left/right/both/none), condition, owner |
| **Lighting** | Description, source, mood, time of day |
| **Continuity Notes** | Concern, severity (LOW/MEDIUM/HIGH), category, affected characters |

### Production Reliability

- **Local OpenAI SDK Integration** connecting directly to vLLM or Ollama OpenAI-compatible server
- **Per-scene error isolation** — one bad scene does not abort the full analysis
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
│   ├── __init__.py          # Package init, exports __version__
│   ├── _version.py          # Single source of truth for version string (2.0.0)
│   ├── main.py              # FastAPI app instance + legacy routes
│   ├── api.py               # Structured APIRouter — all /api/v1 endpoints
│   ├── schema.py            # Pydantic v2 models (SceneContinuity, etc.)
│   ├── granite.py           # Local IBM Granite 4.1 integration layer
│   ├── utils.py             # File I/O helpers + text pre-processing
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
│   ├── scripts/             # Extracted screenplay text (.txt)
│   └── call_sheets/         # Extracted call sheet text (.txt)
│
├── .env                     # Local configuration (never committed)
├── .env.example             # Safe template for collaborators
├── requirements.txt         # Python dependencies
├── .gitignore
└── README.md
```

---

## API Endpoints

All structured endpoints are available under the `/api/v1` prefix.  
Legacy endpoints from `main.py` remain on their original paths for backwards compatibility.

### GET /api/v1/health

Liveness probe. Returns API version and local Granite configuration status.

```json
{
  "status": "ok",
  "version": "2.0.0",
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

**Full pipeline:** upload → extract → split → Local IBM Granite analysis per scene.  
Returns a `SceneContinuity` object for every scene in the screenplay.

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

## Local IBM Granite 4.1 Integration

### Overview

The `GraniteClient` class in `app/granite.py` manages the local Granite inference lifecycle using the OpenAI Python SDK:

```
GRANITE_BASE_URL (http://localhost:8000/v1) ──▶ OpenAI SDK Client ──▶ Local Granite Inference Server
                                                                            model: ibm-granite/granite-4.1
                                                                            temperature: 0.0
                                                                            max_tokens: 1024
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

### Connection & Configuration

| Setting | Environment Variable | Default | Detail |
|---|---|---|---|
| Inference Base URL | `GRANITE_BASE_URL` | `http://localhost:8000/v1` | OpenAI-compatible local API base URL |
| Model ID | `GRANITE_MODEL` | `ibm-granite/granite-4.1` | Local Granite model name |
| API Key | `GRANITE_API_KEY` | `EMPTY` | Optional key for local server |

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

## Environment Variables

Create a `.env` file in the project root:

```env
# Local IBM Granite 4.1 inference server base URL
GRANITE_BASE_URL=http://localhost:8000/v1

# Local IBM Granite 4.1 model identifier
GRANITE_MODEL=ibm-granite/granite-4.1
```

| Variable | Required | Default | Description |
|---|---|---|---|
| `GRANITE_BASE_URL` | ❌ | `http://localhost:8000/v1` | Local OpenAI-compatible server endpoint |
| `GRANITE_MODEL` | ❌ | `ibm-granite/granite-4.1` | Local Granite model tag |

> **Security:** `.env` is listed in `.gitignore` and is **never committed**. Use `.env.example` as a safe template for collaborators.

---

## Installation & Setup

### Prerequisites

- Python 3.11+
- Local inference runner for IBM Granite 4.1 (vLLM, Ollama, LM Studio, etc.)

---

### Step 1: Start Local Granite Inference Server

Before launching the FastAPI backend, start your local OpenAI-compatible inference server serving IBM Granite 4.1.

**Option A: Using vLLM**
```bash
python -m vllm.entrypoints.openai.api_server --model ibm-granite/granite-4.1
```

**Option B: Using Ollama**
```bash
ollama run granite4.1
```

---

### Step 2: Install & Launch VERSE API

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
```

**5. Run the FastAPI application**
```bash
uvicorn app.main:app --reload
```

**6. Open the interactive API docs**
```
http://127.0.0.1:8000/docs
```

---

## Testing the API

### Health check
```bash
curl http://127.0.0.1:8000/api/v1/health
```

### Parse a screenplay (no AI)
```bash
curl -X POST http://127.0.0.1:8000/api/v1/parse-script \
  -F "file=@screenplay.pdf"
```

### Full Granite analysis
```bash
curl -X POST http://127.0.0.1:8000/api/v1/analyse-script \
  -F "file=@screenplay.pdf"
```

### Single scene analysis
```bash
curl -X POST http://127.0.0.1:8000/api/v1/analyse-scene \
  -H "Content-Type: application/json" \
  -d '{
    "scene_text": "INT. KITCHEN - NIGHT\n\nSarah enters carrying a coffee mug in her right hand.",
    "scene_id": "SCENE_001"
  }'
```

---

## Dependencies

| Package | Version | Purpose |
|---|---|---|
| `fastapi` | 0.139.2 | Web framework |
| `uvicorn` | 0.51.0 | ASGI server |
| `pydantic` | 2.13.4 | Data validation |
| `openai` | >=1.0.0 | OpenAI API client for local Granite server |
| `pymupdf` | 1.28.0 | PDF extraction |
| `python-docx` | 1.2.0 | DOCX extraction |
| `python-multipart` | 0.0.32 | File upload support |

---

## Current Implementation Status

| Component | Status |
|---|---|
| FastAPI application (v2.0.0) | ✅ Complete |
| PDF / DOCX / TXT extraction | ✅ Complete |
| Table extraction (PDF + DOCX) | ✅ Complete |
| Text normalisation & cleaning | ✅ Complete |
| Scene splitting engine | ✅ Complete |
| Pydantic v2 schema layer | ✅ Complete |
| Local IBM Granite 4.1 integration | ✅ Complete |
| OpenAI SDK integration | ✅ Complete |
| Per-scene error isolation | ✅ Complete |
| Call sheet parser | ✅ Complete |
| Swagger / OpenAPI documentation | ✅ Auto-generated |
| Environment-based configuration | ✅ Complete |
| `.gitignore` hardening | ✅ Complete |

---

## Roadmap

| Feature | Status |
|---|---|
| `GET /api/v1/scene/{id}` — retrieve stored scene | ⏳ Planned |
| `GET /api/v1/continuity-data` — full script continuity export | ⏳ Planned |
| Scene database (SQLite / PostgreSQL) | ⏳ Planned |
| Cross-scene continuity diffing | ⏳ Planned |
| Continuity knowledge graph | ⏳ Planned |
| Vision model integration (frame analysis) | ⏳ Planned |
| Automated continuity checker (scene-to-scene) | ⏳ Planned |
| Streaming scene analysis | ⏳ Planned |
| Production dashboard UI | ⏳ Planned |

---

## API Documentation

| Interface | URL |
|---|---|
| Swagger UI | `http://127.0.0.1:8000/docs` |
| ReDoc | `http://127.0.0.1:8000/redoc` |
| OpenAPI JSON | `http://127.0.0.1:8000/openapi.json` |

---

## Author

**Mohd Arslaan Ayub**  
Script Intelligence Engineer

Developer of the Continuity Script Intelligence module, focused on screenplay parsing, structured continuity extraction, and local IBM Granite 4.1 integration for AI-assisted film production workflows.

Part of the **VERSE** ecosystem — Visual & Explainable Reasoning for Semantic Evolution.
