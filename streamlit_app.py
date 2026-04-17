"""Streamlit UI for Smart Study Notes Assistant."""

from __future__ import annotations

import os
from typing import Any

import httpx
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from smart_study_notes.schemas import ProcessResponse, StudyMode

API_URL = os.environ.get("STUDY_API_URL", "http://127.0.0.1:8000").rstrip("/")
USE_LOCAL = os.environ.get("STUDY_USE_LOCAL_PIPELINE", "").lower() in (
    "1",
    "true",
    "yes",
)


def _run_local(notes: str, mode: StudyMode) -> ProcessResponse:
    from smart_study_notes.pipeline.orchestrator import StudyPipeline

    pipeline = StudyPipeline()
    material = pipeline.run(notes, mode)
    return ProcessResponse(success=True, material=material)


def _run_api(notes: str, mode: StudyMode) -> ProcessResponse:
    payload = {"notes": notes, "mode": mode.value}
    with httpx.Client(timeout=180.0) as client:
        r = client.post(f"{API_URL}/api/v1/process", json=payload)
        r.raise_for_status()
        data: dict[str, Any] = r.json()
    return ProcessResponse.model_validate(data)


def _render_material(data: ProcessResponse) -> None:
    if not data.success or data.material is None:
        st.error(data.error or "Processing failed.")
        return
    m = data.material
    st.success("Study material ready.")

    st.subheader("Cleaned notes")
    st.markdown(m.cleaned_notes)

    st.subheader("Summary")
    st.markdown(m.summary)

    st.subheader("Simplified / explained")
    st.markdown(m.simplified)

    st.subheader("Quiz")
    for i, q in enumerate(m.quiz, start=1):
        with st.expander(f"Question {i}", expanded=i <= 2):
            st.markdown(f"**{q.question}**")
            for j, choice in enumerate(q.choices):
                label = chr(65 + j)
                mark = "✓ " if j == q.correct_index else ""
                st.markdown(f"- **{label}.** {mark}{choice}")
            if q.explanation:
                st.caption("Explanation")
                st.info(q.explanation)


def main() -> None:
    st.set_page_config(
        page_title="Smart Study Notes Assistant",
        page_icon="📚",
        layout="wide",
    )
    st.title("Smart Study Notes Assistant")
    st.caption(
        "Multi-agent pipeline: clean → summarize → simplify → quiz. "
        f"Backend: **{'in-process pipeline' if USE_LOCAL else API_URL}**."
    )

    notes = st.text_area(
        "Paste your notes",
        height=220,
        placeholder="Lecture snippets, messy bullets, textbook paragraphs…",
    )
    mode = st.radio(
        "Mode",
        options=list(StudyMode),
        format_func=lambda m: {
            StudyMode.quick: "Quick — short summary, small quiz",
            StudyMode.exam: "Exam — dense summary, larger quiz",
            StudyMode.learn: "Learn — deep explanations, medium quiz",
        }.get(m, m.value),
        horizontal=True,
    )

    if st.button("Generate study material", type="primary"):
        if not notes.strip():
            st.warning("Add some notes first.")
            return
        with st.spinner("Running agents (this may take a minute)…"):
            try:
                if USE_LOCAL:
                    resp = _run_local(notes.strip(), mode)
                else:
                    resp = _run_api(notes.strip(), mode)
            except httpx.HTTPError as e:
                st.error(f"API request failed: {e}")
                st.info(
                    "Start the API with `uvicorn smart_study_notes.api.main:app --reload` "
                    "or set `STUDY_USE_LOCAL_PIPELINE=1` to run the pipeline inside Streamlit."
                )
                return
            except Exception as e:  # noqa: BLE001
                st.error(str(e))
                return
        _render_material(resp)


if __name__ == "__main__":
    main()
