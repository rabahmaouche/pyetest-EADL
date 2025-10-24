import pytest
from server import app, loadClubs, loadCompetitions


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_server_start_index(client):
    rv = client.get('/')
    assert rv.status_code == 200
    template = app.jinja_env.get_template('index.html')
    assert template.render() == rv.get_data(as_text=True)


def test_pages_return_correct_html_get(client, route, page):
    rv = client.get(route, follow_redirects=True)
    assert rv.status_code == 200
    template = app.jinja_env.get_template(page)
    assert template.render() == rv.get_data(as_text=True)


def test_login_club(client, email='admin@irontemple.com'):
    rv = client.post('/showSummary', data=dict(email=email), follow_redirects=True)
    assert rv.status_code == 200
    assert rv.data.decode().find("Welcome, {}".format(email)) != -1