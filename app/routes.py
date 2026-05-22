from flask import Blueprint, redirect, render_template, request
from app import db
from app.models import URL
import secrets

main = Blueprint('main', __name__)

@main.route('/')
def home():
    return render_template('index.html')


@main.route('/shorten', methods=['POST'])
def shorten():
    long_url = request.form.get('long_url')
    if not long_url:
        return render_template('index.html', error='Please provide a URL to shorten.')
    
    short_code = secrets.token_urlsafe(5)[:5]
    while URL.query.filter_by(short_code=short_code).first():
        short_code = secrets.token_urlsafe(5)[:5]

    new_url = URL(long_url=long_url, short_code=short_code)
    db.session.add(new_url)
    db.session.commit()
    return render_template('index.html', short_code=short_code, long_url=long_url)

@main.route('/<short_code>')
def redirect_url(short_code):
    url_entry = URL.query.filter_by(short_code=short_code).first()
    if url_entry:
        url_entry.clicks += 1
        db.session.commit()
        return redirect(url_entry.long_url)
    else:
        return render_template('index.html', error='Short URL not found.')
    