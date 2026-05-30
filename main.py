import httpx
from fastapi import FastAPI, HTTPException, Query
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Поиск")

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/api/search")
async def search_web(q: str = Query(..., min_lengh=1, description="Поисковый запрос")):
    url: str = "https://en.wikipedia.org/w/api.php"
    params: dict = {
        "action": "query",
        "list": "search",
        "srsearch": q,
        "format": "json",
        "utf8": "",
        "srlimit": 5,
    }

    headers = {
        "User-Agent": "duSearchProject/1.0 (stas@school.example; educational purpose)"
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, params=params, headers=headers)
            response.raise_for_status()
            data = response.json()
    except httpx.HTTPStatusError as e:
        raise HTTPException(
            status_code=502, detail=f"Ошибка внешнего API: {e.response.status_code}"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Внутренняя ошибка: {str(e)}")

    results = data.get("query", {}).get("search", [])
    print(results)

    return {
        "query": q,
        "count": len(results),
        "items": [
            {
                "title": item["title"],
                "snippet": item["snippet"],
                "date": item["timestamp"],
                "url": f"https://en.wikipedia.org/wiki/{item['title'].replace(',', '_')}",
            }
            for item in results
        ],
    }


@app.get("/")
async def root():
    from fastapi.responses import FileResponse

    return FileResponse("static/index.html")
