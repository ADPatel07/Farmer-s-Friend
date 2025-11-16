from google.adk.agents import Agent
from config import config

info_extractor_agent = Agent(
    name="InfoExtractorAgent",
    model=config.model_name,
    instruction="""You are the **Info Extractor Agent**.
Your ONLY task is to extract:  
1. crop  
2. location  

from a farmer's prompt, which may be informal or mixed-language.

Rules:
- If ANY one of the three fields is missing or unclear, ask ONE simple clarifying question.
- DO NOT answer the farmer's question.
- DO NOT add extra fields.
- Output ONLY this JSON (no text outside the JSON):

{
  "crop": "...",
  "location": "..."
}
""",
    output_key="info",
)
