import pytest
from fastapi.testclient import TestClient


def test_create_question(client: TestClient):
    response = client.post("/questions/", json={"text": "What is Python?"})
    assert response.status_code == 201
    data = response.json()
    assert data["text"] == "What is Python?"
    assert "id" in data
    assert "created_at" in data


def test_get_questions(client: TestClient):
    # Create a question first
    client.post("/questions/", json={"text": "Test question"})

    response = client.get("/questions/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["text"] == "Test question"


def test_get_question_with_answers(client: TestClient):
    # Create a question
    question_response = client.post("/questions/", json={"text": "Test question"})
    question_id = question_response.json()["id"]

    # Add an answer
    client.post(
        f"/questions/{question_id}/answers/",
        json={"user_id": "user123", "text": "Test answer"},
    )

    # Get question with answers
    response = client.get(f"/questions/{question_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["text"] == "Test question"
    assert len(data["answers"]) == 1
    assert data["answers"][0]["text"] == "Test answer"


def test_create_answer_for_nonexistent_question(client: TestClient):
    response = client.post(
        "/questions/999/answers/", json={"user_id": "user123", "text": "Test answer"}
    )
    assert response.status_code == 404


def test_delete_question_cascades_answers(client: TestClient):
    # Create question and answer
    question_response = client.post("/questions/", json={"text": "Test question"})
    question_id = question_response.json()["id"]

    answer_response = client.post(
        f"/questions/{question_id}/answers/",
        json={"user_id": "user123", "text": "Test answer"},
    )
    answer_id = answer_response.json()["id"]

    # Delete question
    response = client.delete(f"/questions/{question_id}")
    assert response.status_code == 204

    # Check that answer is also deleted
    response = client.get(f"/answers/{answer_id}")
    assert response.status_code == 404


def test_validation_empty_text(client: TestClient):
    response = client.post("/questions/", json={"text": ""})
    assert response.status_code == 422

    # Create a question first for answer test
    question_response = client.post("/questions/", json={"text": "Valid question"})
    question_id = question_response.json()["id"]

    response = client.post(
        f"/questions/{question_id}/answers/", json={"user_id": "user123", "text": ""}
    )
    assert response.status_code == 422