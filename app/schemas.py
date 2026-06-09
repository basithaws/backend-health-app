from pydantic import BaseModel, Field, EmailStr, field_validator
from datetime import date

class PatientBase(BaseModel):
    full_name: str = Field(..., min_length=1, max_length=100)
    dob: date
    email: EmailStr
    glucose: float = Field(..., gt=0, description="Glucose level in mg/dL")
    haemoglobin: float = Field(..., gt=0, description="Haemoglobin level in g/dL")
    cholesterol: float = Field(..., gt=0, description="Cholesterol level in mg/dL")

    @field_validator('dob')
    @classmethod
    def validate_dob(cls, v: date) -> date:
        if v > date.today():
            raise ValueError("Date of birth cannot be a future date.")
        return v

class PatientCreate(PatientBase):
    pass

class PatientResponse(PatientBase):
    id: int
    remarks: str

    class Config:
        from_attributes = True