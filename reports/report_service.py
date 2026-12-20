import sqlite3
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_reports():
    connection = sqlite3.connect("market_news.db")

    query = "SELECT * FROM news"
    df = pd.read_sql_query(query, connection)

    connection.close()

    # Generate CSV report
    df.to_csv("reports/news_report.csv", index=False)

    # Generate Excel report
    df.to_excel("reports/news_report.xlsx", index=False)

    # Generate PDF report
    pdf = canvas.Canvas("reports/news_report.pdf", pagesize=A4)

    pdf.drawString(50, 800, "Market News Classifier Report")

    y = 760

    for index, row in df.iterrows():
        text = f"{row['id']}. {row['news_text']} - {row['category']}"

        pdf.drawString(50, y, text[:100])
        y -= 25

        if y < 50:
            pdf.showPage()
            y = 800

    pdf.save()

    print("CSV report generated successfully!")
    print("Excel report generated successfully!")
    print("PDF report generated successfully!")