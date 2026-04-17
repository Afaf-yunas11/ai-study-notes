from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from smart_study_notes.config import get_settings
from smart_study_notes.pipeline.orchestrator import StudyPipeline
from smart_study_notes.schemas import ProcessRequest, ProcessResponse

_settings = get_settings()
app = FastAPI(title=_settings.api_title, version=_settings.api_version)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

_pipeline = StudyPipeline()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/v1/process", response_model=ProcessResponse)
def process_notes(body: ProcessRequest) -> ProcessResponse:
    try:
        material = _pipeline.run(body.notes, body.mode)
        return ProcessResponse(success=True, material=material)
    except Exception as exc:  # noqa: BLE001
        return ProcessResponse(success=False, error=str(exc))
