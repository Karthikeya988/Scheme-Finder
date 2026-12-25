
from app.schemas.applicant import ApplicantProfile
from app.schemas.eligibility import VerificationStatus
from app.schemas.eligibility import (
    EligibilityRule,
    EligibilityResult,
    EligibilityStatus,
    RuleEvaluation,
    RuleOperator,
    RuleStatus
)


def get_applicant_value(profile, attribute):
    data = profile.model_dump()

    if attribute not in data:
        return None

    return data[attribute]


def evaluate_rule(value, rule):
    if value is None:
        return RuleStatus.UNKNOWN, "Applicant information is missing"

    required = rule.required_value

    if rule.operator == RuleOperator.EQ:
        passed = value == required

    elif rule.operator == RuleOperator.NEQ:
        passed = value != required

    elif rule.operator == RuleOperator.LTE:
        passed = value <= required

    elif rule.operator == RuleOperator.GTE:
        passed = value >= required

    elif rule.operator == RuleOperator.IN:
        passed = value in required

    elif rule.operator == RuleOperator.NOT_IN:
        passed = value not in required

    else:
        return RuleStatus.REVIEW, "Unsupported rule operator"

    if passed:
        return RuleStatus.PASS, "Condition satisfied"

    return RuleStatus.FAIL, "Condition not satisfied"


def check_eligibility(profile, scheme_id, rules):

    evaluations = []

    for rule in rules:

        if rule.scheme_id != scheme_id:
            continue

        value = get_applicant_value(profile, rule.attribute)

        if rule.verification_status != VerificationStatus.VERIFIED:
            status = RuleStatus.REVIEW
            reason = (
                f"Rule verification status: "
                f"{rule.verification_status.value}"
            )

        else:
            status, reason = evaluate_rule(value, rule)
            
        evaluations.append(
            RuleEvaluation(
                rule_id=rule.rule_id,
                attribute=rule.attribute,
                applicant_value=value,
                required_value=rule.required_value,
                status=status,
                reason=reason
            )
        )

    mandatory_results = [
        (rule, evaluation)
        for rule in rules
        if rule.scheme_id == scheme_id and rule.mandatory
        for evaluation in evaluations
        if evaluation.rule_id == rule.rule_id
    ]

    if not mandatory_results:
        final_status = EligibilityStatus.REVIEW_REQUIRED
        summary = "No applicable mandatory rules were found"

    elif any(result.status == RuleStatus.FAIL
             for _, result in mandatory_results):
        final_status = EligibilityStatus.NOT_ELIGIBLE
        summary = "At least one verified mandatory condition failed"

    elif any(result.status == RuleStatus.REVIEW
             for _, result in mandatory_results):
        final_status = EligibilityStatus.REVIEW_REQUIRED
        summary = "One or more mandatory rules require verification"

    elif any(result.status == RuleStatus.UNKNOWN
             for _, result in mandatory_results):
        final_status = EligibilityStatus.INSUFFICIENT_INFORMATION
        summary = "Required applicant information is missing"

    else:
        final_status = EligibilityStatus.ELIGIBLE
        summary = "All applicable mandatory conditions passed"

    return EligibilityResult(
        scheme_id=scheme_id,
        status=final_status,
        evaluations=evaluations,
        summary=summary
    )
