from fastapi import FastAPI, UploadFile, File
import os
import shutil

app = FastAPI(
    title="Wearo AI Engine",
    description="AI Fashion Virtual Try-On Backend",
    version="0.1"
)

# ===========================
# Create Required Folders
# ===========================

PERSON_FOLDER = "uploads/person"
CLOTH_FOLDER = "uploads/cloth"
OUTPUT_FOLDER = "outputs"

os.makedirs(PERSON_FOLDER, exist_ok=True)
os.makedirs(CLOTH_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ===========================
# Home API
# ===========================

@app.get("/")
def home():
    return {
        "app": "Wearo AI Engine",
        "version": "0.1",
        "status": "Running"
    }

# ===========================
# Upload Person Image
# ===========================

@app.post("/upload/person")
async def upload_person(file: UploadFile = File(...)):
    file_path = os.path.join(PERSON_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "status": "success",
        "message": "Person image uploaded successfully.",
        "filename": file.filename
    }

# ===========================
# Upload Cloth Image
# ===========================

@app.post("/upload/cloth")
async def upload_cloth(file: UploadFile = File(...)):
    file_path = os.path.join(CLOTH_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "status": "success",
        "message": "Cloth image uploaded successfully.",
        "filename": file.filename
    }

# ===========================
# Generate AI Outfit (Placeholder)
# ===========================

@app.post("/generate")
async def generate():

    person_files = os.listdir(PERSON_FOLDER)
    cloth_files = os.listdir(CLOTH_FOLDER)

    if len(person_files) == 0:
        return {
            "status": "error",
            "message": "Please upload a person image first."
        }

    if len(cloth_files) == 0:
        return {
            "status": "error",
            "message": "Please upload a cloth image first."
        }

    person_image = person_files[0]
    cloth_image = cloth_files[0]

    return {
        "status": "success",
        "message": "Ready for Virtual Try-On AI",
        "person_image": person_image,
        "cloth_image": cloth_image,
        "next_step": "Connect AI Model"
    }