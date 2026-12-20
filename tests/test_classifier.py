from classifier.news_classifier import classify_news


def test_funding_news():
    news = "ABC company raised $50 million in funding"
    assert classify_news(news) == "Funding"


def test_hiring_news():
    news = "ABC company is hiring new employees"
    assert classify_news(news) == "Hiring"


def test_expansion_news():
    news = "ABC company opened a new office"
    assert classify_news(news) == "Expansion"


def test_partnership_news():
    news = "ABC company announced a partnership"
    assert classify_news(news) == "Partnerships"


def test_other_news():
    news = "ABC company released a new product"
    assert classify_news(news) == "Other"