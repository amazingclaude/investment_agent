from app.core.models import IntentResult, Intent
from app.core.llm_client import get_client, get_intent_model

SYSTEM_INSTRUCTIONS = """You are an intent router for a Lloyds retail investing assistant.
Classify the user's query into exactly one intent from this set:
- choose_investing_account
- pension_contribution_guidance
- product_info_education
- unknown

Rules:
- choose_investing_account: choosing/opening/selecting an investing account type (ISA/share dealing/18–25 accounts).
- pension_contribution_guidance: questions about pension contributions, workplace/personal pensions, salary sacrifice.
- product_info_education: explain concepts (fees, risk, ETFs, funds, diversification) without choosing a specific product for them.
- unknown: unclear or unrelated.

Return:
- intent: one of the enum values above
- confidence: 0.0–1.0 (how certain you are)
- rationale: short reason (1 sentence)
- signals: optional keywords or cues you used
Keep it concise and do not answer the user’s question.
"""

def route_intent_llm(user_text: str) -> IntentResult:
    client = get_client()
    model = get_intent_model()

    try:
        # Structured Outputs with Pydantic model (OpenAI Responses.parse). :contentReference[oaicite:5]{index=5}
        resp = client.responses.parse(
            model=model,
            input=[
                {"role": "system", "content": SYSTEM_INSTRUCTIONS},
                {"role": "user", "content": user_text},
            ],
            text_format=IntentResult,
        )
        result: IntentResult = resp.output_parsed

        # Extra sanity guard (optional)
        if result.intent == Intent.unknown:
            result.confidence = min(result.confidence, 0.55)

        return result

    except Exception as e:
        # Conservative fallback
        return IntentResult(
            intent=Intent.unknown,
            confidence=0.0,
            rationale=f"Router failure: {type(e).__name__}",
            signals={}
        )
