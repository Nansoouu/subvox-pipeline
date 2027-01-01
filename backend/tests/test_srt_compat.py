"""Vérification hors ligne du routage des sous-titres."""

from unittest.mock import AsyncMock

import httpx
import pytest

from core import openrouter
from core.config import settings
from core.pipeline.steps.translate import step_translate

SRT = "1\n00:00:01,000 --> 00:00:02,000\n" + "Bonjour " * 12
TRANSLATED = "1\n00:00:09,000 --> 00:00:10,000\nHello"


@pytest.fixture
def requests_sent(monkeypatch):
    calls = []
    monkeypatch.setattr(settings, "TRANSLATION_PROVIDER", "openai_compat")
    monkeypatch.setattr(settings, "SRT_BASE_URL", "https://example.org/prefix/v1/")
    monkeypatch.setattr(settings, "SRT_MODEL", "team/translation")
    monkeypatch.setattr(settings, "SRT_API_KEY", "example")
    monkeypatch.setattr(settings, "DEEPSEEK_API_KEY", "unrelated")
    monkeypatch.setattr(openrouter, "_CACHE", {})
    monkeypatch.setattr(openrouter, "call_openrouter", AsyncMock(side_effect=AssertionError))

    async def send(client, request, **kwargs):
        assert not client.follow_redirects
        calls.append(request)
        return httpx.Response(200, json={"choices": [{"message": {"content": TRANSLATED}}]})

    monkeypatch.setattr(httpx.AsyncClient, "send", send)
    return calls


async def test_translation_keeps_timing_and_isolates_cache(requests_sent):
    import json

    for text in [SRT, SRT, SRT + "autre fin"]:
        result = await openrouter.translate_srt(text, "fr", "en")
        assert result == "1\n00:00:01,000 --> 00:00:02,000\nHello"
    assert len(requests_sent) == 2
    req = requests_sent[0]
    assert str(req.url) == "https://example.org/prefix/v1/chat/completions"
    assert req.headers["authorization"] == "Bearer example"
    body = json.loads(req.content)
    assert body["model"] == "team/translation"
    assert body["messages"][-1]["content"].endswith(SRT)
    settings.SRT_MODEL = "other"
    await openrouter.translate_srt(SRT, "fr", "en")
    settings.SRT_BASE_URL = "http://127.0.0.1:8080/v1"
    settings.SRT_API_KEY = ""
    await openrouter.translate_srt(SRT, "fr", "en")
    assert len(requests_sent) == 4
    assert "authorization" not in requests_sent[-1].headers
    openrouter.call_openrouter.assert_not_called()


@pytest.mark.parametrize("url", ["", "http://example.org/v1", "https://host/v1#x", "https://host?x",
                                 "https://@example.org", "https://host/v1/chat/completions"])
async def test_invalid_base_never_calls_another_provider(requests_sent, url):
    settings.SRT_BASE_URL = url
    assert await openrouter.translate_srt(SRT, "fr", "en") is None
    assert requests_sent == []
    openrouter.call_openrouter.assert_not_called()


@pytest.mark.parametrize("status", [200, 307, 401, 429, 503])
async def test_failed_translation_keeps_original_without_retry(requests_sent, status, monkeypatch):
    send = AsyncMock(return_value=httpx.Response(status, headers={"Location": "https://example.org/other"},
                                                json={"choices": []}))
    monkeypatch.setattr(httpx.AsyncClient, "send", send)
    result = await step_translate("demo", SRT, "fr", "en")
    assert result.data["srt_to_burn"] == SRT
    send.assert_awaited_once()
    openrouter.call_openrouter.assert_not_called()
    assert not openrouter._CACHE


async def test_default_route_and_same_language(requests_sent, monkeypatch):
    settings.TRANSLATION_PROVIDER = "deepseek"
    call = AsyncMock(return_value=(TRANSLATED, 100, 20))
    monkeypatch.setattr(openrouter, "call_openrouter", call)
    assert await openrouter.translate_srt(SRT, "fr", "fr") == SRT
    await openrouter.translate_srt(SRT, "fr", "en")
    call.assert_awaited_once()
    assert call.await_args.kwargs["model"] == openrouter.PRIMARY_MODEL
    assert not requests_sent


async def test_long_subtitles_use_same_provider_for_every_chunk(requests_sent, monkeypatch):
    import json

    from core.pipeline import telemetry

    monkeypatch.setattr(telemetry, "set_step_progress", AsyncMock())
    text = "\n\n".join(
        f"{i + 1}\n00:{i // 60:02}:{i % 60:02},000 --> 00:{i // 60:02}:{i % 60:02},900\nBonjour {i}."
        for i in range(121)
    )

    async def translate(client, request, **kwargs):
        requests_sent.append(request)
        content = json.loads(request.content)["messages"][-1]["content"].split("\n\n", 1)[1]
        return httpx.Response(200, json={"choices": [{"message": {"content": content.replace("Bonjour", "Hi")}}]})

    monkeypatch.setattr(httpx.AsyncClient, "send", translate)
    result = await step_translate("demo", text, "fr", "en")
    assert len(requests_sent) == result.data["chunk_ok"] == 3
    assert result.data["srt_to_burn"].strip() == text.replace("Bonjour", "Hi")
    openrouter.call_openrouter.assert_not_called()
