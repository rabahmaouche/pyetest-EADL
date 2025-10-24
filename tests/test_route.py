import pytest

from server import app

def test_server_started(client):
    response = client.get('/')
    print(response.status_code)
    assert response.status_code == 200



def test_summary_print_on_email_invalid(client):
    response = client.post('/showSummary',data={"email":"jhk@gmail.com"}, follow_redirects=True)
    assert response.status_code == 404

def test_summary_print_on_email_valid(client):
    response = client.post('/showSummary',data={"email":"admin@irontemple.com"}, follow_redirects=True)
    assert response.status_code == 200

def test_book_places_valid_competition_mail(client):
    response = client.get(f"book/{'Fall Classic'}/{'Iron Temple'}",follow_redirects=True)
    assert response.status_code == 200
    assert response.get_data().decode().find("Fall Classic") != -1
    assert response.get_data().decode().find("13") != -1

def test_book_places_invalid_competition_mail(client):
    response = client.get(f"book/{'wrong_COMP'}/{'wrong_EMAIL'}",follow_redirects=False)
    assert response.status_code == 302


@pytest.mark.parametrize("username,password,expected",[
    ("admin","2001",200),
    ("admin","wrong_pass",403),
    ("wrong_username","wrong_pass",403),
    ("wrong_username","2001",403)
])
def test_login_admin_valid_email_password(client,username,password,expected):
    response = client.post("/admin",data={"username":username,'password':password},follow_redirects=True)
    assert response.status_code == expected

def test_logout_redirect(client):
    response = client.get('/logout', follow_redirects=False)
    assert response.status_code == 302
