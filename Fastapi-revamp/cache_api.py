from fastapi import FastAPI
from bs4 import BeautifulSoup
import requests
import time

app=FastAPI()

cache_data=[]
last_fetch_time=0

@app.get("/news")
def fetch_data():
    global cache_data, last_fetch_time
    start_time = time.time()
    if time.time()- last_fetch_time>60:
        print("Fetching Fresh Data")
        url="https://news.ycombinator.com/"
        response=requests.get(url, timeout=15, headers={"User-Agent":"Mozilla/5.0"})
        response.raise_for_status()

        soup=BeautifulSoup(response.text, "html.parser")

        cache_data=[
            item.text for item in soup.find_all("span", class_="titleline")
        ]
        last_fetch_time=time.time()
    else:
        print("using cached data")
    end_time=time.time()
    time_taken=round(end_time - start_time, 4)
    print("Time Taken: ", time_taken)
    return {
        "time_taken": time_taken,
        "cache_data": cache_data[:5]
    }




# cache api+ pagination logic 


# from fastapi import FastAPI, HTTPException
# from bs4 import BeautifulSoup
# import requests
# import time

# app = FastAPI()

# # Cache storage
# cache_data = []
# last_fetch_time = 0

# @app.get("/news")
# def fetch_data(page: int = 1, limit: int = 5):
#     global cache_data, last_fetch_time

#     # Validate pagination inputs
#     if page < 1 or limit < 1:
#         raise HTTPException(
#             status_code=400,
#             detail="page and limit must be greater than 0"
#         )

#     start_time = time.time()

#     # Check whether the cache has expired
#     if time.time() - last_fetch_time > 60:
#         print("Fetching fresh data")

#         url = "https://news.ycombinator.com/"

#         response = requests.get(
#             url,
#             timeout=15,
#             headers={"User-Agent": "Mozilla/5.0"}
#         )
#         response.raise_for_status()

#         soup = BeautifulSoup(response.text, "html.parser")

#         # Extract and cache news titles
#         cache_data = [
#             item.get_text(strip=True)
#             for item in soup.select("span.titleline")
#         ]

#         last_fetch_time = time.time()

#     else:
#         print("Using cached data")

#     # Pagination
#     start = (page - 1) * limit
#     end = start + limit

#     paginated_data = cache_data[start:end]

#     # Calculate execution time
#     time_taken = round(time.time() - start_time, 4)

#     print("Time taken:", time_taken)

#     return {
#         "page": page,
#         "limit": limit,
#         "total_news": len(cache_data),
#         "total_pages": (len(cache_data) + limit - 1) // limit,
#         "time_taken": time_taken,
#         "data": paginated_data
#     }
