"""Traduction SRT vers un serveur Chat Completions choisi par le worker."""

from urllib.parse import urlsplit

import httpx

from core.logging_setup import get_logger

logger = get_logger(__name__)


def chat_url(base: str) -> str:
    """Une base d'API, sans identifiants ni paramètres. HTTP limité à la boucle locale."""
    url = urlsplit(base)
    host, port = url.hostname, url.port
    if not host or not base.isascii() or any(c.isspace() or not c.isprintable() for c in base):
        raise ValueError
    authority = f"[{host}]" if ":" in host else host
    if port == 0 or url.netloc.lower() != authority + (f":{port}" if port else ""):
        raise ValueError
    if any(c in base for c in ("?", "#", "\\")) or url.path.rstrip("/").endswith("/chat/completions"):
        raise ValueError
    if url.scheme != "https" and not (url.scheme == "http" and host in {"localhost", "127.0.0.1", "::1"}):
        raise ValueError
    return base.rstrip("/") + "/chat/completions"


async def request_translation(
    url: str, model: str, key: str, messages: list[dict], timeout: float,
) -> str | None:
    """Un seul envoi. Aucun repli vers un autre fournisseur en cas d'erreur."""
    headers = {"Authorization": f"Bearer {key}"} if key else {}
    try:
        async with httpx.AsyncClient(timeout=timeout, follow_redirects=False, trust_env=False) as client:
            response = await client.post(
                url,
                headers=headers,
                json={"model": model, "messages": messages, "stream": False},
            )
            if response.status_code != 200:
                logger.warning("Traduction SRT refusée (HTTP %s)", response.status_code)
                return None
            choice = response.json()["choices"][0]
            if choice.get("finish_reason") not in (None, "stop"):
                return None
            text = choice["message"]["content"]
            return text if isinstance(text, str) else None
    except (httpx.HTTPError, httpx.InvalidURL, ValueError, KeyError, IndexError, TypeError, AttributeError):
        logger.warning("Serveur de traduction SRT indisponible ou réponse invalide")
        return None
