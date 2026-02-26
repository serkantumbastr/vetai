from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, Field


class Species(str, Enum):
    cat = "cat"
    dog = "dog"


class UrgencyLevel(str, Enum):
    low = "Low"
    medium = "Medium"
    high = "High"
    critical = "Critical"


class DifferentialDiagnosis(BaseModel):
    diagnosis: str
    probability: float = Field(ge=0, le=1)
    rationale: str


class ClinicalAssistantRequest(BaseModel):
    patient_id: Optional[str] = None
    species: Species
    breed: str
    age_years: float
    sex: str
    neutered: bool
    symptoms: List[str]
    physical_exam: List[str]
    blood_parameters: dict[str, float] = Field(default_factory=dict)
    imaging_findings: List[str] = Field(default_factory=list)


class ClinicalAssistantResponse(BaseModel):
    differentials: List[DifferentialDiagnosis]
    recommended_tests: List[str]
    urgency: UrgencyLevel
    treatment_approaches: List[str]
    literature_summary: str
    red_flags: List[str]
