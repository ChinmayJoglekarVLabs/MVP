from app.core.config import settings


def generate_insight(summary: str):
    observations = [
        "Detected concentration in key variables.",
        "Quality checks suggest some missing values to address.",
    ]
    next_steps = [
        "Prioritize columns with highest missing percentage.",
        "Build targeted dashboard widgets for top drivers.",
    ]
    if settings.llm_provider != "none":
        observations.append("Optional LLM provider configured but template mode retained for MVP.")
    return {
        "title": "OpenLake Automated Insight Report",
        "observations": observations,
        "next_steps": next_steps,
    }
