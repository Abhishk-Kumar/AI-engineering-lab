
from fastapi import FastAPI, HTTPException
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/news")
def get_news(page: int = 1, limit: int = 5):
    if page < 1 or limit < 1:
        raise HTTPException(
            status_code=400,
            detail="page and limit must be greater than 0"
        )

    url = "https://news.ycombinator.com/"

    try:
        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=str(e))

    soup = BeautifulSoup(response.text, "html.parser")

    titles = [
        item.get_text(strip=True)
        for item in soup.select(".titleline > a")
    ]

    start = (page - 1) * limit
    end = start + limit

    return {
        "page": page,
        "limit": limit,
        "total_length": len(titles),
        "data": titles[start:end]
    }
