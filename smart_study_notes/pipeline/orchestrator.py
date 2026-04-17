from smart_study_notes.agents import (
    CleaningAgent,
    QuizAgent,
    SimplificationAgent,
    SummarizationAgent,
)
from smart_study_notes.schemas import StudyMaterial, StudyMode


class StudyPipeline:
    """Runs the multi-agent study pipeline in a fixed order."""

    def __init__(self) -> None:
        self._clean = CleaningAgent()
        self._summarize = SummarizationAgent()
        self._simplify = SimplificationAgent()
        self._quiz = QuizAgent()

    def run(self, raw_notes: str, mode: StudyMode) -> StudyMaterial:
        cleaned = self._clean.run(raw_notes)
        summary = self._summarize.run(cleaned, mode)
        combined_for_simplify = (
            f"## Cleaned notes\n{cleaned}\n\n## Summary\n{summary}"
        )
        simplified = self._simplify.run(combined_for_simplify, mode)
        quiz_context = "\n\n---\n\n".join([cleaned, summary, simplified])
        quiz = self._quiz.run(quiz_context, mode)
        return StudyMaterial(
            cleaned_notes=cleaned,
            summary=summary,
            simplified=simplified,
            quiz=quiz,
            mode=mode,
            meta={
                "pipeline_version": "1",
                "agents": ["cleaning", "summarization", "simplification", "quiz"],
            },
        )
