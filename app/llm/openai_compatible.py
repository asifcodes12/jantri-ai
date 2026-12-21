from typing import Optional

import httpx

from app.domain.errors import LLMError


class OpenAICompatibleClient:
    """Works with Groq, OpenRouter, Gemini (OpenAI endpoint), Ollama, and others."""

    def __init__(self, base_url: str, api_key: Optional[str], model: str,
                 timeout: float = 60.0, http: Optional[httpx.Client] = None) -> None:
        self._base_url = base_url.rstrip("/")
        self._api_key = api_key or ""
        self._model = model
        self._http = http or httpx.Client(timeout=timeout)

    def complete(self, system: str, user: str) -> str:
        try:
            response = self._http.post(
                f"{self._base_url}/chat/completions",
                headers={"Authorization": f"Bearer {self._api_key}"},
                json={
                    "model": self._model,
                    "temperature": 0.8,
                    "messages": [
                        {"role": "system", "content": system},
                        {"role": "user", "content": user},
                    ],
                },
            )
        except httpx.HTTPError as exc:
            raise LLMError(f"LLM provider tak pahunch nahi paya: {exc}") from exc

        if response.status_code != 200:
            raise LLMError(f"LLM error {response.status_code}: {response.text[:300]}")
        try:
            return response.json()["choices"][0]["message"]["content"]
        except (KeyError, IndexError, ValueError) as exc:
            raise LLMError("LLM ka jawab samajh nahi aaya") from exc
