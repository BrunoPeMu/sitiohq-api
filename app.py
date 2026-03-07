from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Dict
import re

app = FastAPI(
    title="SitioHQ / AlquilaConExito Content API",
    version="2.0.0",
    description="API para research de keywords, clusters y oportunidades de contenido"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class KeywordResearchRequest(BaseModel):
    topic: str = Field(..., description="Tema o keyword principal")
    site: str = Field(default="alquilaconexito", description="Proyecto o sitio")
    language: str = Field(default="es", description="Idioma")
    geo: str = Field(default="ES", description="País o mercado")


def clean_topic(topic: str) -> str:
    topic = topic.strip().lower()
    topic = re.sub(r"\s+", " ", topic)
    return topic


def build_secondary_keywords(topic: str) -> List[str]:
    return [
        f"{topic} rentable",
        f"{topic} rentabilidad",
        f"{topic} merece la pena",
        f"{topic} cómo funciona",
        f"{topic} ventajas y desventajas",
    ]


def build_long_tail(topic: str) -> List[str]:
    return [
        f"cuánto se gana con {topic}",
        f"cómo empezar con {topic}",
        f"qué impuestos tiene {topic}",
        f"errores comunes en {topic}",
        f"consejos para {topic}",
        f"es legal {topic}",
    ]


def build_comparisons(topic: str) -> List[str]:
    return [
        f"{topic} vs alquiler tradicional",
        f"{topic} vs larga duración",
        f"{topic} vs alquiler vacacional",
        f"{topic} vs alquilar por habitaciones",
    ]


def build_questions(topic: str) -> List[str]:
    return [
        f"¿{topic} es rentable?",
        f"¿cuánto se puede ganar con {topic}?",
        f"¿qué gastos tiene {topic}?",
        f"¿qué riesgos tiene {topic}?",
        f"¿para quién merece la pena {topic}?",
    ]


def detect_intent(keyword: str) -> str:
    k = keyword.lower()

    transactional_terms = ["contratar", "comprar", "precio", "servicio", "empresa"]
    commercial_terms = ["mejor", "comparativa", "vs", "merece la pena", "rentable"]
    informational_terms = ["cómo", "qué", "guía", "errores", "consejos", "impuestos"]
    navigational_terms = ["airbnb", "booking", "idealista"]

    if any(term in k for term in transactional_terms):
        return "transaccional"
    if any(term in k for term in commercial_terms):
        return "comercial"
    if any(term in k for term in informational_terms):
        return "informacional"
    if any(term in k for term in navigational_terms):
        return "navegacional"
    return "informacional"


def build_cluster_opportunities(topic: str) -> Dict[str, List[str]]:
    return {
        "pillar": [
            f"guía completa sobre {topic}",
        ],
        "strategic_articles": [
            f"cuánto se gana con {topic}",
            f"{topic} merece la pena",
            f"ventajas y desventajas de {topic}",
            f"errores habituales en {topic}",
        ],
        "supporting_content": [
            f"qué impuestos tiene {topic}",
            f"cómo empezar con {topic}",
            f"qué necesitas para {topic}",
            f"consejos prácticos para {topic}",
        ],
    }


def suggest_next_content(topic: str) -> List[str]:
    return [
        f"Guía completa: {topic}",
        f"Comparativa: {topic} vs alquiler tradicional",
        f"Cuánto se gana con {topic}",
        f"Errores comunes en {topic}",
        f"Checklist para empezar con {topic}",
    ]


@app.get("/")
def home():
    return {"status": "API sitiohq funcionando"}


@app.post("/keyword-research")
def keyword_research(data: KeywordResearchRequest):
    topic = clean_topic(data.topic)

    secondary_keywords = build_secondary_keywords(topic)
    long_tail = build_long_tail(topic)
    comparisons = build_comparisons(topic)
    questions = build_questions(topic)
    cluster_opportunities = build_cluster_opportunities(topic)

    all_keywords = [topic] + secondary_keywords + long_tail + comparisons

    intent_map = [{"keyword": kw, "intent": detect_intent(kw)} for kw in all_keywords]

    return {
        "topic": topic,
        "site": data.site,
        "language": data.language,
        "geo": data.geo,
        "main_keyword": topic,
        "secondary_keywords": secondary_keywords,
        "long_tail_keywords": long_tail,
        "comparisons": comparisons,
        "questions": questions,
        "search_intent_map": intent_map,
        "cluster_opportunities": cluster_opportunities,
        "next_content_recommendations": suggest_next_content(topic),
        "trend_status": "unknown",
        "notes": [
            "Esta versión genera estructura SEO útil.",
            "El siguiente paso es conectar fuentes reales de datos."
        ]
    }
