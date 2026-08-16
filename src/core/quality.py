import hashlib
import logging
from typing import Dict, Any, List, Tuple

logger = logging.getLogger("rag.quality")


class DataQualityValidator:
    """
    Enterprise Data Quality Framework to validate incoming documents,
    detect duplicates, isolate corrupt/empty documents, and compute checksums.
    """

    def __init__(self):
        self.seen_checksums: set = set()

    def validate_document(self, content: str, title: str, metadata: Dict[str, Any]) -> Tuple[bool, List[str], str]:
        errors = []
        checksum = hashlib.sha256(content.encode("utf-8")).hexdigest()

        # Check 1: Empty or whitespace-only document
        if not content or not content.strip():
            errors.append("Empty or blank document content.")

        # Check 2: Short / Low-information document
        if len(content.strip()) < 20:
            errors.append("Document length below minimum threshold (20 characters).")

        # Check 3: Duplicate checksum detection
        if checksum in self.seen_checksums:
            errors.append("Duplicate document detected via SHA-256 checksum matching.")

        # Check 4: Metadata validation
        if not title or not title.strip():
            errors.append("Missing required document title.")

        is_valid = len(errors) == 0
        if is_valid:
            self.seen_checksums.add(checksum)
            logger.info(f"Document '{title}' passed quality validation. Checksum: {checksum[:8]}")
        else:
            logger.warning(f"Document '{title}' failed quality validation: {errors}")

        return is_valid, errors, checksum
