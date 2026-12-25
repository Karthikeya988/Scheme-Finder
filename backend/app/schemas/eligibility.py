
from enum import Enum
from typing import Any, Optional

from pydantic import BaseModel, Field


class RuleOperator(str, Enum):
    EQ = "EQ"
    NEQ = "NEQ"
    LTE = "LTE"
    GTE = "GTE"
    IN = "IN"
    NOT_IN = "NOT_IN"


class RuleStatus(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    UNKNOWN = "UNKNOWN"
    REVIEW = "REVIEW"


class VerificationStatus(str, Enum):
    VERIFIED = "VERIFIED"
    PARTIALLY_VERIFIED = "PARTIALLY_VERIFIED"
    CONFLICTING_SOURCE = "CONFLICTING_SOURCE"
    NEEDS_CONFIRMATION = "NEEDS_CONFIRMATION"
    UNVERIFIED = "UNVERIFIED"


class EligibilityStatus(str, Enum):
    ELIGIBLE = "ELIGIBLE"
    NOT_ELIGIBLE = "NOT_ELIGIBLE"
    REVIEW_REQUIRED = "REVIEW_REQUIRED"
    INSUFFICIENT_INFORMATION = "INSUFFICIENT_INFORMATION"


class EligibilityRule(BaseModel):
    rule_id: str
    scheme_id: str
    rule_category: str
    attribute: str
    operator: RuleOperator
    required_value: Any
    mandatory: bool = True
    verification_status: VerificationStatus
    academic_year: Optional[str] = None
    source_id: Optional[str] = None
    notes: Optional[str] = None


class RuleEvaluation(BaseModel):
    rule_id: str
    attribute: str
    applicant_value: Any = None
    required_value: Any
    status: RuleStatus
    reason: str


class EligibilityResult(BaseModel):
    scheme_id: str
    status: EligibilityStatus
    evaluations: list[RuleEvaluation] = Field(default_factory=list)
    summary: str
