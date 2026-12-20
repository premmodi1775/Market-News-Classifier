def classify_news(news):

    news = news.lower()

    categories = {
        "Funding": ["funding", "investment", "raised $"],
        "Hiring": ["hiring", "recruited", "employees"],
        "Expansion": ["expansion", "new office"],
        "Partnerships": ["partnership", "collaboration"]
    }

    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in news:
                return category

    return "Other"