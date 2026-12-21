from datetime import date

from fastapi.testclient import TestClient

from app.api.dependencies import get_service
from app.main import create_app
from tests.test_reading_service import FakeLLM, make_service


def client_with(llm):
    app = create_app()
    app.dependency_overrides[get_service] = lambda: make_service(llm)
    return TestClient(app)


def test_chart_endpoint_works_without_llm():
    r = client_with(FakeLLM()).post("/api/chart", json={"birth_date": "2002-05-14"})
    assert r.status_code == 200 and r.json()["moon_nakshatra"].startswith("Rohini")


def test_reading_endpoint():
    r = client_with(FakeLLM()).post("/api/reading", json={"birth": {"birth_date": "2002-05-14", "birth_time": "09:30"}})
    assert r.status_code == 200 and r.json()["text"] == "fake reading"


def test_bad_date_rejected():
    r = client_with(FakeLLM()).post("/api/chart", json={"birth_date": "not-a-date"})
    assert r.status_code == 422


def test_unconfigured_llm_gives_clear_error():
    from app.llm.unconfigured import UnconfiguredLLMClient
    r = client_with(UnconfiguredLLMClient()).post("/api/reading", json={"birth": {"birth_date": "2002-05-14"}})
    assert r.status_code == 502 and "LLM" in r.json()["error"]


def test_homepage_served():
    assert client_with(FakeLLM()).get("/").status_code == 200
