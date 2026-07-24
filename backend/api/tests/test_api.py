from fastapi.testclient import TestClient

from backend.api.main import app


client = TestClient(app)


def test_health() -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["simulation_mode"] is True


def test_cluster_and_workloads() -> None:
    cluster = client.get("/api/cluster")
    workloads = client.get("/api/workloads")
    assert cluster.status_code == 200
    assert len(cluster.json()["telemetry"]) == 4
    assert workloads.status_code == 200
    assert any(item["workload_id"] == "NOVA-001" for item in workloads.json()["items"])


def test_decision_analysis() -> None:
    response = client.post(
        "/api/decisions/analyze",
        json={"workload_id": "NOVA-001", "mode": "Balanced"},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["workload"]["workload_id"] == "NOVA-001"
    assert payload["selected_gpu"]["gpu_id"].startswith("GPU-")
