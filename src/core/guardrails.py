import re
import logging
from typing import Tuple, List

logger = logging.getLogger("rag.guardrails")


class GuardrailsEngine:
    """
    Enterprise Guardrails Engine enforcing input query validation,
    prompt injection detection, grounding/citation verification,
    and PII redaction.
    """

    def __init__(self):
        self.injection_patterns = [
            r"ignore previous instructions",
            r"system prompt",
            r"reveal your secrets",
            r"override rule",
            r"jailbreak"
        ]
        self.pii_email_pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
        self.pii_ssn_pattern = r"\b\d{3}-\d{2}-\d{4}\b"

    def validate_input(self, query: str) -> Tuple[bool, str]:
        # 1. Prompt injection check
        for pattern in self.injection_patterns:
            if re.search(pattern, query, re.IGNORECASE):
                logger.warning(f"Guardrails blocked query due to prompt injection pattern: '{pattern}'")
                return False, "Query rejected due to security policy violation (prompt injection detected)."

        # 2. Maximum query length check
        if len(query) > 2000:
            return False, "Query exceeds maximum permitted length (2000 characters)."

        return True, "Valid"

    def verify_grounding(self, response_text: str, context_chunks: List[str]) -> float:
        """
        Calculates a grounding score (0.0 - 1.0) measuring how closely
        the generated answer aligns with retrieved context documents.
        """
        if not context_chunks:
            return 0.0

        full_context = " ".join(context_chunks).lower()
        response_words = set(response_text.lower().split())
        
        if not response_words:
            return 0.0

        overlap = sum(1 for word in response_words if len(word) > 4 and word in full_context)
        score = min(1.0, round(overlap / max(1, len(response_words) * 0.4), 2))
        return score

    def sanitize_pii(self, text: str) -> str:
        """
        Redacts sensitive PII (Email addresses, SSNs) prior to LLM submission or client output.
        """
        sanitized = re.sub(self.pii_email_pattern, "[REDACTED_EMAIL]", text)
        sanitized = re.sub(self.pii_ssn_pattern, "[REDACTED_SSN]", sanitized)
        return sanitized
