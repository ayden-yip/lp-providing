from __future__ import annotations

from urllib.parse import quote

from pm_lp.config import Settings
from pm_lp.http import fetch_json


def market_by_slug(slug: str, settings: Settings) -> dict:
    return fetch_json(f"{settings.gamma_api_url}/markets/slug/{quote(slug)}")


def rewards_current(settings: Settings) -> dict:
    return fetch_json(f"{settings.clob_api_url}/rewards/markets/current")


def rewards_search(query: str, page_size: int, settings: Settings) -> dict:
    query_value = quote(query)
    return fetch_json(
        f"{settings.clob_api_url}/rewards/markets/multi?q={query_value}&page_size={page_size}"
    )


def book_by_token(token_id: str, settings: Settings) -> dict:
    return fetch_json(f"{settings.clob_api_url}/book?token_id={quote(token_id)}")
