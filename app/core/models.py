from enum import Enum
from pydantic import BaseModel, Field
from typing import Dict, List, Optional, Any, Literal

class Intent(str, Enum):
    choose_investing_account = "choose_investing_account"
    pension_contribution_guidance = "pension_contribution_guidance"
    product_info_education = "product_info_education"
    unknown = "unknown"

class IntentResult(BaseModel):
    intent: Intent
    confidence: float = Field(ge=0.0, le=1.0)
    rationale: Optional[str] = None
    signals: Dict[str, Any] = Field(default_factory=dict)

class ClarificationQuestion(BaseModel):
    question: str
    options: List[str]
    mapping: Dict[str, Intent]  # option -> intent

class RouterResponse(BaseModel):
    status: Literal["resolved", "needs_clarification"]
    intent: Optional[Intent] = None
    confidence: Optional[float] = None
    clarification: Optional[ClarificationQuestion] = None
    raw: Optional[IntentResult] = None
