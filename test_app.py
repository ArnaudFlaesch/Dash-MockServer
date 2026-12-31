from pathlib import Path

import pytest
from flask.testing import FlaskClient

from app import DEFAULT_MESSAGE, MOCKED_METHODS, MOCKED_RESPONSES, NOT_FOUND_MESSAGE, app, find_mocked_file

assert app.static_folder is not None
STATIC_DIR = Path(app.static_folder)
FRAGMENTS = [fragment for fragment, _ in MOCKED_RESPONSES]


@pytest.fixture
def client() -> FlaskClient:
    return app.test_client()


def test_default_route(client: FlaskClient) -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.text == DEFAULT_MESSAGE


@pytest.mark.parametrize(
    ("path", "filename"),
    [
        ("/openweatherapi/weather?q=Paris", "openweatherapi/weather_paris.json"),
        ("/openweatherapi/forecast?q=Paris", "openweatherapi/forecast_paris.json"),
        ("/steam/ISteamUser/GetPlayerSummaries/v0002/", "steam/playerData.json"),
        ("/steam/IPlayerService/GetOwnedGames/v0001/", "steam/ownedGames.json"),
        ("/steam/ISteamUserStats/GetPlayerAchievements/v0001/", "steam/halfLife2Episode2Stats.json"),
        ("/strava/oauth/token", "strava/stravaTokenResponse.json"),
        ("/strava/api/v3/athlete/activities?page=1", "strava/stravaActivitiesData.json"),
        ("/strava/api/v3/athlete", "strava/stravaAthleteData.json"),
        ("/airParif/commune/75056", "airParif/airParifForecastResponse.json"),
        ("/airParif/couleurs", "airParif/airParifColorsResponse.json"),
    ],
)
@pytest.mark.parametrize("method", MOCKED_METHODS)
def test_mocked_routes(client: FlaskClient, method: str, path: str, filename: str) -> None:
    response = client.open(path, method=method)
    assert response.status_code == 200
    assert response.mimetype == "application/json"
    assert response.data == (STATIC_DIR / filename).read_bytes()


@pytest.mark.parametrize("filename", [filename for _, filename in MOCKED_RESPONSES])
def test_mocked_file_exists(filename: str) -> None:
    assert (STATIC_DIR / filename).is_file()


def test_specific_fragments_come_first() -> None:
    # A fragment contained in a later one would shadow it, making it unreachable.
    for index, fragment in enumerate(FRAGMENTS):
        shadowed = [later for later in FRAGMENTS[index + 1 :] if fragment in later]
        assert not shadowed, f"{fragment!r} shadows {shadowed}"


@pytest.mark.parametrize(("fragment", "filename"), MOCKED_RESPONSES)
def test_find_mocked_file(fragment: str, filename: str) -> None:
    assert find_mocked_file(f"prefix/{fragment}/suffix") == filename


def test_find_mocked_file_without_match() -> None:
    assert find_mocked_file("unknown") is None


@pytest.mark.parametrize("method", MOCKED_METHODS)
def test_unknown_route(client: FlaskClient, method: str) -> None:
    response = client.open("/unknown", method=method)
    assert response.status_code == 200
    assert response.text == NOT_FOUND_MESSAGE


@pytest.mark.parametrize("method", ["PUT", "DELETE"])
def test_unsupported_method(client: FlaskClient, method: str) -> None:
    response = client.open("/strava/oauth/token", method=method)
    assert response.status_code == 405
