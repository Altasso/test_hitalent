import logging
from fastapi import FastAPI
from app.api import questions, answers

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Q&A Service API",
    description="A simple API for questions and answers",
    version="1.0.0"
)

app.include_router(questions.router)
app.include_router(answers.router)


@app.get("/")
def read_root():
    return {"message": "Welcome to Q&A Service API"}


@app.on_event("startup")
def startup_event():
    logger.info("Starting Q&A Service API")


@app.on_event("shutdown")
def shutdown_event():
    logger.info("Shutting down Q&A Service API")