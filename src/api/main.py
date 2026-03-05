from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="SARASA Medical AI",
    description="Enterprise-grade clinical reasoning platform",
    version="0.0.1"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "SARASA Medical AI"}

@app.get("/")
def root():
    return {"message": "SARASA Medical AI - Clinical Reasoning Engine"}
