from fastapi import FastAPI
from pydantic import BaseModel

from classifier.news_classifier import classify_news
from database.db import create_table, insert_news
from services.audit_service import create_audit_table, log_action

app = FastAPI(title="Market News Classifier API")

create_table()
create_audit_table()


class NewsRequest(BaseModel):
    news_text: str


@app.get("/")
def home():
    return {"message": "Market News Classifier API is running"}


@app.post("/classify")
def classify(request: NewsRequest):
    category = classify_news(request.news_text)

    news_id = insert_news(request.news_text, category)
    log_action(news_id, "NEWS_CLASSIFIED", category)

    return {
        "news_id": news_id,
        "news": request.news_text,
        "category": category
    }