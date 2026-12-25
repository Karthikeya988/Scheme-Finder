from app.schemas.eligibility import VerificationStatus
from app.schemas.applicant import ApplicantProfile
from app.schemas.eligibility import (
    EligibilityRule,
    EligibilityStatus
)
from app.services.eligibility_engine import check_eligibility


# Sample applicant
applicant = ApplicantProfile(
    domicile_state="Telangana",
    caste_category="SC",
    annual_family_income=180000,
    residence_area="RURAL"
)


# Sample rules for testing only
rules = [
    EligibilityRule(
        rule_id="TEST001",
        scheme_id="TEST_SCHEME",
        rule_category="Caste",
        attribute="caste_category",
        operator="EQ",
        required_value="SC",
        mandatory=True,
        verification_status=VerificationStatus.VERIFIED
    ),
    EligibilityRule(
        rule_id="TEST002",
        scheme_id="TEST_SCHEME",
        rule_category="Income",
        attribute="annual_family_income",
        operator="LTE",
        required_value=250000,
        mandatory=True,
        verification_status=VerificationStatus.VERIFIED
    ),
    EligibilityRule(
        rule_id="TEST003",
        scheme_id="TEST_SCHEME",
        rule_category="Domicile",
        attribute="domicile_state",
        operator="EQ",
        required_value="Telangana",
        mandatory=True,
        verification_status=VerificationStatus.VERIFIED
    )
]


result = check_eligibility(
    profile=applicant,
    scheme_id="TEST_SCHEME",
    rules=rules
)

print("\nEligibility Test Result")
print("----------------------")
print("Scheme:", result.scheme_id)
print("Status:", result.status.value)
print("Summary:", result.summary)

for evaluation in result.evaluations:
    print(
        evaluation.rule_id,
        evaluation.attribute,
        evaluation.status.value,
        evaluation.reason
    )

assert result.status == EligibilityStatus.ELIGIBLE

print("\nTEST PASSED")
