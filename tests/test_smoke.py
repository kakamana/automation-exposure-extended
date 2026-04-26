from fastapi.testclient import TestClient

from api.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_exposure_known_occupation():
    r = client.post("/exposure", json={"occupation": "Bookkeeper"})
    assert r.status_code == 200
    body = r.json()
    assert 0 <= body["composite"] <= 1
    assert body["transition_paths"]


def test_exposure_unknown_occupation():
    r = client.post("/exposure", json={"occupation": "Definitely Not An Occupation"})
    assert r.status_code == 404


def test_panel_has_required_columns():
    from automation_exposure.data import make_panel

    df = make_panel(seed=42).head(50)
    for col in ["occupation", "task", "fo_automation_prob",
                "llm_exposure_score", "employment_count", "wage"]:
        assert col in df.columns
