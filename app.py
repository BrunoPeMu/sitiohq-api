"""
api_enhanced.py
=================

This module defines an enhanced FastAPI application that exposes endpoints for
keyword research and site auditing. It builds upon a basic keyword research
service by incorporating additional SEO metrics (search volume, competition,
CPC), trend analysis, People Also Ask questions, content clustering and
interlinking suggestions. These enhancements are designed to support a
content pipeline for a blog such as AlquilaConÉxito, where comprehensive
keyword research and topic clustering are essential for effective SEO.

The code is organised in a modular fashion. Helper functions encapsulate
logic for generating keyword variations, fetching metrics and trends from
placeholder services, clustering content opportunities, and generating
interlinking recommendations. While the current implementation returns
static example values or placeholders, it is structured to allow easy
integration with real-world data sources (such as DataForSEO, Google Trends
or SerpApi) by replacing the dummy implementations with API calls.

Endpoints
---------

* ``GET /`` – health‑check endpoint that returns a simple status message.
* ``POST /keyword-research`` – accepts a topic and returns a detailed
  keyword research report including keyword variations, SEO metrics, trend
  status, questions, cluster opportunities and interlinking suggestions.
* ``POST /site-audit`` – accepts a list of URLs from an existing site and
  returns placeholder lists of topics already covered and content gaps.

Example usage:

    uvicorn api_enhanced:app --reload

Then send a POST request to ``/keyword-research`` with JSON like
``{"topic": "alquiler por habitaciones"}`` to receive the research report.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Dict, Any
import re

app = FastAPI(
    title="SitioHQ / AlquilaConExito Content API",
    version="3.0.0",
    description=(
        "API mejorada para investigación de keywords, clusters de contenido y "
        "oportunidades de interlinking. Esta versión incluye métricas SEO, "
        "estado de tendencias, preguntas de People Also Ask y análisis básico "
        "del contenido existente en un sitio."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class KeywordResearchRequest(BaseModel):
    """Request body model for the ``/keyword-research`` endpoint."""

    topic: str = Field(..., description="Tema o keyword principal a analizar")
    site: str = Field(default="alquilaconexito", description="Proyecto o sitio")
    language: str = Field(default="es", description="Idioma de la investigación")
    geo: str = Field(default="ES", description="País o mercado objetivo")


class SiteAuditRequest(BaseModel):
    """Request body model for the ``/site-audit`` endpoint."""

    urls: List[str] = Field(
        ..., description="Lista de URLs del sitio a analizar en busca de temas cubiertos"
    )


# ---------------------------------------------------------------------------
# Helper functions
#
# The functions below encapsulate logic for keyword variations, fetching SEO
# metrics and trends, generating cluster opportunities and interlinking. In
# production you should replace placeholder implementations with real data
# retrieval from external services.
# ---------------------------------------------------------------------------


def clean_topic(topic: str) -> str:
    """Normalise and clean the topic string."""
    topic = topic.strip().lower()
    topic = re.sub(r"\s+", " ", topic)
    return topic


def build_secondary_keywords(topic: str) -> List[str]:
    """Generate a list of secondary keywords from the main topic."""
    return [
        f"{topic} rentable",
        f"{topic} rentabilidad",
        f"{topic} merece la pena",
        f"{topic} cómo funciona",
        f"{topic} ventajas y desventajas",
    ]


def build_long_tail(topic: str) -> List[str]:
    """Generate long-tail keyword variations for the topic."""
    return [
        f"cuánto se gana con {topic}",
        f"cómo empezar con {topic}",
        f"qué impuestos tiene {topic}",
        f"errores comunes en {topic}",
        f"consejos para {topic}",
        f"es legal {topic}",
    ]


def build_comparisons(topic: str) -> List[str]:
    """Create comparison phrases for the main topic."""
    return [
        f"{topic} vs alquiler tradicional",
        f"{topic} vs larga duración",
        f"{topic} vs alquiler vacacional",
        f"{topic} vs alquilar por habitaciones",
    ]


def build_questions(topic: str) -> List[str]:
    """Generate basic questions about the topic."""
    return [
        f"¿{topic} es rentable?",
        f"¿cuánto se puede ganar con {topic}?",
        f"¿qué gastos tiene {topic}?",
        f"¿qué riesgos tiene {topic}?",
        f"¿para quién merece la pena {topic}?",
    ]


def fetch_keyword_metrics(keyword: str) -> Dict[str, float]:
    """
    Fetch SEO metrics for a keyword.

    In a production environment this function would query an external API
    (e.g. DataForSEO, SerpApi) to obtain real values for search volume,
    competition and cost per click (CPC). Here we return placeholder values
    for demonstration purposes.
    """
    return {
        "search_volume": 5400.0,
        "competition": 0.42,
        "cpc": 0.37,
    }


def get_trend_status(keyword: str) -> str:
    """
    Determine the trend status of a keyword.

    In production this function would analyse Google Trends or other
    time-series data to determine whether interest in the keyword is
    rising, stable or declining. It currently returns 'unknown'.
    """
    return "unknown"


def fetch_people_also_ask(topic: str) -> List[str]:
    """
    Retrieve People Also Ask questions for a topic.

    A production implementation might query services like SerpApi or scrape
    Google's People Also Ask box to obtain real questions. For now we
    return sample questions.
    """
    return [
        f"¿Cómo comenzar con {topic}?",
        f"¿Cuánto cuesta {topic}?",
        f"¿Cuánto se gana con {topic}?",
        f"¿Es {topic} legal?",
    ]


def detect_intent(keyword: str) -> str:
    """
    Heuristically classify the search intent of a keyword.

    We categorise keywords into informational, commercial, transactional or
    navigational based on the presence of certain terms. This is a simple
    heuristic and should be refined or replaced with a more robust intent
    classifier in production.
    """
    k = keyword.lower()
    transactional_terms = ["contratar", "comprar", "precio", "servicio", "empresa"]
    commercial_terms = ["mejor", "comparativa", "vs", "merece la pena", "rentable"]
    informational_terms = [
        "cómo",
        "qué",
        "guía",
        "errores",
        "consejos",
        "impuestos",
    ]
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
    """
    Suggest a cluster of content opportunities around the topic.

    The cluster consists of a pillar page (main guide), several strategic
    articles that tackle important sub-topics, and supporting content that
    answers common questions or provides context. In production you would
    derive these lists from search results and keyword intent analysis.
    """
    return {
        "pillar": [f"guía completa sobre {topic}"],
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


def suggest_interlinking(cluster: Dict[str, List[str]]) -> List[Dict[str, str]]:
    """
    Generate suggestions for internal linking within a content cluster.

    Each strategic article and supporting piece should link back to the
    pillar page to strengthen topic authority. The pillar may also link
    to strategic articles. A more sophisticated implementation could
    recommend bidirectional links and contextual anchor text.
    """
    suggestions = []
    pillar = cluster.get("pillar", [])[0] if cluster.get("pillar") else None
    if pillar:
        for section in cluster.get("strategic_articles", []) + cluster.get("supporting_content", []):
            suggestions.append({"from": section, "to": pillar})
    return suggestions


def suggest_next_content(topic: str) -> List[str]:
    """
    Provide a list of next content ideas related to the topic.

    This list can serve as inspiration for further posts that build out the
    content cluster. It should be refined based on real keyword data and
    user questions.
    """
    return [
        f"Guía completa: {topic}",
        f"Comparativa: {topic} vs alquiler tradicional",
        f"Cuánto se gana con {topic}",
        f"Errores comunes en {topic}",
        f"Checklist para empezar con {topic}",
    ]


def audit_site_pages(urls: List[str]) -> Dict[str, List[str]]:
    """
    Analyse a list of site pages to identify covered topics and content gaps.

    A production implementation would fetch each URL, extract headings and
    keywords, and compare them with planned clusters to identify missing
    content. Here we return placeholder lists for demonstration.
    """
    covered_topics = ["alquiler vacacional", "alquiler por habitaciones"]
    content_gaps = ["alquiler de media estancia", "coliving"]
    return {"covered_topics": covered_topics, "content_gaps": content_gaps}


# ---------------------------------------------------------------------------
# API endpoints
# ---------------------------------------------------------------------------


@app.get("/")
def home() -> Dict[str, str]:
    """Health‑check endpoint."""
    return {"status": "API sitiohq funcionando"}


@app.post("/keyword-research")
def keyword_research(data: KeywordResearchRequest) -> Dict[str, Any]:
    """
    Perform keyword research for a given topic.

    This endpoint uses helper functions to build keyword variations, fetch SEO
    metrics, determine trend status, retrieve People Also Ask questions,
    generate content cluster opportunities and interlinking suggestions.

    Returns a structured JSON object containing all of this information.
    """
    topic = clean_topic(data.topic)
    secondary_keywords = build_secondary_keywords(topic)
    long_tail = build_long_tail(topic)
    comparisons = build_comparisons(topic)
    questions = build_questions(topic)
    paa_questions = fetch_people_also_ask(topic)
    cluster = build_cluster_opportunities(topic)
    interlinking = suggest_interlinking(cluster)

    # Combine all keywords for intent and metrics analysis
    all_keywords = [topic] + secondary_keywords + long_tail + comparisons
    intent_map = [{"keyword": kw, "intent": detect_intent(kw)} for kw in all_keywords]
    metrics = fetch_keyword_metrics(topic)
    trend = get_trend_status(topic)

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
        "paa_questions": paa_questions,
        "search_intent_map": intent_map,
        "metrics": metrics,
        "trend_status": trend,
        "cluster_opportunities": cluster,
        "interlinking_suggestions": interlinking,
        "next_content_recommendations": suggest_next_content(topic),
        "notes": [
            "Los valores de métricas y tendencias son de ejemplo y deberían "
            "sustituirse por datos reales obtenidos de servicios externos."
        ],
    }


@app.post("/site-audit")
def site_audit(data: SiteAuditRequest) -> Dict[str, List[str]]:
    """
    Analyse existing site content to find covered topics and content gaps.

    Accepts a list of URLs and returns two lists: topics already covered on
    those pages and potential gaps that could be addressed with new content.
    """
    audit_result = audit_site_pages(data.urls)
    return audit_result
