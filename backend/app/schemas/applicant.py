
from datetime import date
from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator


class CasteCategory(str, Enum):
    SC = "SC"
    ST = "ST"
    BC = "BC"
    EBC = "EBC"
    MINORITY = "MINORITY"
    DISABLED = "DISABLED"
    OTHER = "OTHER"
    UNKNOWN = "UNKNOWN"


class ResidenceArea(str, Enum):
    RURAL = "RURAL"
    URBAN = "URBAN"
    UNKNOWN = "UNKNOWN"


class EducationLevel(str, Enum):
    SCHOOL = "SCHOOL"
    INTERMEDIATE = "INTERMEDIATE"
    UNDERGRADUATE = "UNDERGRADUATE"
    DIPLOMA = "DIPLOMA"
    POSTGRADUATE = "POSTGRADUATE"
    OTHER = "OTHER"


class AdmissionType(str, Enum):
    CONVENER = "CONVENER"
    MANAGEMENT = "MANAGEMENT"
    SPOT = "SPOT"
    NRI = "NRI"
    OTHER = "OTHER"
    UNKNOWN = "UNKNOWN"


class ApplicantProfile(BaseModel):

    model_config = ConfigDict(extra="forbid")

    domicile_state: Optional[str] = None

    caste_category: Optional[CasteCategory] = None

    annual_family_income: Optional[int] = Field(
        default=None,
        ge=0
    )

    residence_area: Optional[ResidenceArea] = None

    date_of_birth: Optional[date] = None

    education_level: Optional[EducationLevel] = None

    course_name: Optional[str] = None

    current_class: Optional[int] = Field(
        default=None,
        ge=1,
        le=12
    )

    study_year: Optional[int] = Field(
        default=None,
        ge=1,
        le=10
    )

    admission_type: Optional[AdmissionType] = None

    institution_id: Optional[str] = None

    attendance_percentage: Optional[float] = Field(
        default=None,
        ge=0,
        le=100
    )

    is_renewal: Optional[bool] = None

    other_scholarship_received: Optional[bool] = None

    aadhaar_seeded_bank_account: Optional[bool] = None

    @field_validator("date_of_birth")
    @classmethod
    def validate_date_of_birth(cls, value):
        if value is not None and value > date.today():
            raise ValueError("Date of birth cannot be in the future")
        return value
