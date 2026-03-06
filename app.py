from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "API sitiohq funcionando"}

@app.post("/keyword-research")
def keyword_research(data: dict):
    
    topic = data.get("topic")

    return {
        "topic": topic,
        "trend_status": "growing",
        "main_keywords": [
            topic,
            f"best {topic}",
            f"{topic} tools"
        ],
        "related_keywords": [
            f"{topic} tutorial",
            f"{topic} guide"
        ],
        "opportunities": [
            f"{topic} for beginners",
            f"{topic} for business"
        ]
    }
