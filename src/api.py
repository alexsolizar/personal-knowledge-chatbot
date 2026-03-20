import shutil
import os

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from src.pipeline import KnowledgePipeline
from src.utils.llm_engine import LLMFactory
from src.utils.copilot_engine import CopilotEngine
from src.config.config import LLM_CONFIG

app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize pipeline + LLM
pipeline = KnowledgePipeline()
llm = LLMFactory.create(LLM_CONFIG)
copilot = CopilotEngine(pipeline, llm)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# =========================
# Upload Endpoint
# =========================
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    pipeline.ingest(file_path)

    return {"message": f"{file.filename} uploaded and processed"}


# =========================
# Query Endpoint
# =========================
@app.post("/query")
async def query(data: dict):
    question = data.get("question")

    response = copilot.ask(question)

    return response