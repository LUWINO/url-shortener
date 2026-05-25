import pytest
from app import create_app, db
from app.models import URL

@pytest.fixture
def app():
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()


def test_home_page_loads(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Paste your long URL here...' in response.data
    assert b'Your short URL:' not in response.data


def test_shorten_url(client, app):
    with app.app_context():
        response = client.post('/shorten', data={'long_url': 'https://www.example.com'})
        assert response.status_code == 302
        url_entry = URL.query.first()
        assert url_entry is not None
        assert url_entry.long_url == 'https://www.example.com'
        assert url_entry.short_code is not None
        assert url_entry.clicks == 0


def test_redirect_url(client, app):
    with app.app_context():
        url_entry = URL(long_url='https://www.example.com', short_code='abcde')
        db.session.add(url_entry)
        db.session.commit()

        response = client.get('/abcde')
        assert response.status_code == 302
        assert response.location == 'https://www.example.com'
        url_entry = URL.query.filter_by(short_code='abcde').first()
        assert url_entry.clicks == 1
