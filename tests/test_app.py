from fastapi.testclient import TestClient

from src.app import activities, app


def test_signup_updates_activity_participants():
    original_participants = activities["Chess Club"]["participants"][:]
    email = "newstudent@example.edu"

    try:
        activities["Chess Club"]["participants"] = [
            participant for participant in original_participants if participant != email
        ]

        with TestClient(app) as client:
            response = client.post(f"/activities/Chess Club/signup?email={email}")
            assert response.status_code == 200

            data = client.get("/activities").json()
            assert email in data["Chess Club"]["participants"]
    finally:
        activities["Chess Club"]["participants"] = original_participants
