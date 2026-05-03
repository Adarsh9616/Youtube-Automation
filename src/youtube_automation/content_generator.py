import openai
from youtube_automation.config import settings


def generate_video_metadata(topic: str) -> dict:
    if not settings.openai_api_key:
        raise RuntimeError("OPENAI_API_KEY is required to generate content.")

    openai.api_key = settings.openai_api_key

    prompt = (
        f"Create YouTube video metadata for a creator in the technology space. "
        f"The video topic is: {topic}. Provide a title, description, tags, and a publish summary. "
        "Return JSON with title, description, tags, and recommended upload notes."
    )

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a YouTube content specialist."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.7,
        max_tokens=600,
    )

    content = response.choices[0].message.content.strip()
    return {
        "topic": topic,
        "raw_ai_response": content,
    }
