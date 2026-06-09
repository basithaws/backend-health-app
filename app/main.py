from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from typing import List

from app.schemas import PatientCreate, PatientResponse
from app.database import get_db_records, add_db_record, update_db_record, delete_db_record

app = FastAPI(title="MIRA Medical Intelligence API", version="1.0.0")

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict to explicit domains in production environments
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def run_health_predictive_logic(g: float, h: float, c: float) -> str:
    """Simulates internal AI/ML classification thresholds for health metrics."""
    indicators = []
    if g > 100.0: indicators.append("Elevated Glucose Risk (Prediabetes indicator)")
    elif g < 70.0: indicators.append("Hypoglycemia Warning")
    
    if c > 200.0: indicators.append("Hypercholesterolemia Risk Profile")
    
    if h < 12.0: indicators.append("Low Haemoglobin Threshold (Anemia risk)")
    elif h > 17.5: indicators.append("Elevated Haemoglobin Levels Detected")
    
    if not indicators:
        return "AI Analysis: Patient health markers conform to stable predictive baselines."
    return f"AI Screening Alerts: {'; '.join(indicators)}."

@app.get("/api/patients", response_model=List[PatientResponse])
def read_all_patients():
    return get_db_records()

@app.post("/api/patients", response_model=PatientResponse, status_code=status.HTTP_201_CREATED)
def create_patient_record(payload: PatientCreate):
    remarks = run_health_predictive_logic(payload.glucose, payload.haemoglobin, payload.cholesterol)
    record_dict = payload.model_dump()
    record_dict["remarks"] = remarks
    return add_db_record(record_dict)

@app.put("/api/patients/{patient_id}", response_model=PatientResponse)
def update_patient_record(patient_id: int, payload: PatientCreate):
    remarks = run_health_predictive_logic(payload.glucose, payload.haemoglobin, payload.cholesterol)
    record_dict = payload.model_dump()
    record_dict["remarks"] = remarks
    
    updated = update_db_record(patient_id, record_dict)
    if not updated:
        raise HTTPException(status_code=404, detail="Requested patient history profile does not exist.")
    return updated

@app.delete("/api/patients/{patient_id}", status_code=status.HTTP_200_OK)
def delete_patient_record(patient_id: int):
    success = delete_db_record(patient_id)
    if not success:
        raise HTTPException(status_code=404, detail="Requested patient history profile does not exist.")
    return {"message": "Patient profile mapping successfully purged."}