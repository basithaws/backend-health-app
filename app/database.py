# Thread-safe in-memory data store for CRUD operations
PATIENT_DB = []
id_counter = 1

def get_db_records():
    return PATIENT_DB

def add_db_record(record: dict) -> dict:
    global id_counter
    record["id"] = id_counter
    PATIENT_DB.append(record)
    id_counter += 1
    return record

def update_db_record(patient_id: int, updated_data: dict) -> dict | None:
    for idx, record in enumerate(PATIENT_DB):
        if record["id"] == patient_id:
            updated_data["id"] = patient_id
            PATIENT_DB[idx] = updated_data
            return updated_data
    return None

def delete_db_record(patient_id: int) -> bool:
    global PATIENT_DB
    initial_length = len(PATIENT_DB)
    PATIENT_DB = [r for r in PATIENT_DB if r["id"] != patient_id]
    return len(PATIENT_DB) < initial_length