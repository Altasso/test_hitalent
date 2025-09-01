from datetime import datetime
from typing import List
from pydantic import BaseModel, Field

class AnswerBase(BaseModel):
    user_id: str = Field(..., min_length=1, description="User identifier")
    text: str = Field(..., min_length=1, description="Answer text")

class AnswerCreate(AnswerBase):
    pass

class Answer(AnswerBase):
    id: int
    question_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class QuestionBase(BaseModel):
    text: str = Field(..., min_length=1, description="Question text")

class QuestionCreate(QuestionBase):
    pass

class Question(QuestionBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class QuestionWithAnswers(Question):
    answers: List[Answer] = []