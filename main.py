from reports.report_service import generate_reports
from classifier.news_classifier import classify_news
from database.db import create_table, insert_news
from services.audit_service import create_audit_table, log_action

create_table()
create_audit_table()

news = "ABC company raised $50 million in funding"
category = classify_news(news)

print("News:", news)
print("Category:", category)

news_id = insert_news(news, category)
log_action(news_id, "NEWS_CLASSIFIED", category)

print("Project executed successfully!")
generate_reports()