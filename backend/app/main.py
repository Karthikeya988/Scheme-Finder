
from fastapi import FastAPI

from app.schemas.applicant import ApplicantProfile

app = FastAPI(
    title="Sarkari9 Mitra API",
    description="Government Scheme Discovery and Recommendation System",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Sarkari9 Mitra API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/profiles/validate")
def validate_profile(profile: ApplicantProfile):
    return {
        "message": "Applicant profile structure is valid",
        "profile": profile.model_dump(mode="json")
    }
