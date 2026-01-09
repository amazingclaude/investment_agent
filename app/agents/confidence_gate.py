from app.core.models import IntentResult, ClarificationQuestion, Intent, RouterResponse

CONF_THRESHOLD = 0.70

def needs_clarification(res: IntentResult) -> bool:
    return (res.intent == Intent.unknown) or (res.confidence < CONF_THRESHOLD)

def build_clarification_question() -> ClarificationQuestion:
    options = [
        "Choose an investing account (ISA / Share Dealing / 18–25 account)",
        "Pension contribution guidance (general guidance)",
        "Product info / education (fees, risk, ETFs, basics)",
    ]
    mapping = {
        options[0]: Intent.choose_investing_account,
        options[1]: Intent.pension_contribution_guidance,
        options[2]: Intent.product_info_education,
    }
    return ClarificationQuestion(
        question="Quick check — which best matches your question?",
        options=options,
        mapping=mapping
    )

def gate(res: IntentResult) -> RouterResponse:
    if needs_clarification(res):
        return RouterResponse(
            status="needs_clarification",
            intent=res.intent,
            confidence=res.confidence,
            clarification=build_clarification_question()
        )
    return RouterResponse(
        status="resolved",
        intent=res.intent,
        confidence=res.confidence,
        clarification=None
    )

def resolve_from_clarification(answer: str, q: ClarificationQuestion) -> IntentResult:
    # deterministic resolution (no LLM)
    if answer not in q.mapping:
        return IntentResult(intent=Intent.unknown, confidence=0.0, rationale="Invalid clarification answer")
    return IntentResult(intent=q.mapping[answer], confidence=0.95, rationale="Resolved via clarification")
