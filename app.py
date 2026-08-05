import os
import requests

from datetime import datetime, timezone

from flask import Flask, abort, redirect, render_template, request, url_for
from dotenv import load_dotenv

from data_manager import DataManager
from models import db, Movie
load_dotenv()

BASEDIR = os.path.abspath(os.path.dirname(__file__))
DATABASE = f"sqlite:///{os.path.join(BASEDIR, 'data/movies.db')}"
API_BASE = f"http://www.omdbapi.com/?apikey={os.getenv('OMDB_API_KEY')}"
POSTER_BASE = f"http://img.omdbapi.com/?apikey={os.getenv('OMDB_API_KEY')}"


app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

data_manager = DataManager()


@app.context_processor
def inject_now():
    return {'now': datetime.now(tz=timezone.utc)}

@app.route('/')
def home():
    users = data_manager.get_users()
    return render_template('index.html', users=users)


@app.route('/users', methods=['POST'])
def create_user():
    username = request.form['username']
    if data_manager.create_user(username):
        return redirect(url_for('home', _external=True), code=302)
    abort(400)


@app.route('/users/<int:user_id>/movies', methods=['GET'])
def list_user_movies(user_id: int):
    user = data_manager.get_user(user_id)
    movies = data_manager.get_movies(user_id)
    return render_template('movies.html', movies=movies, user=user)


@app.route('/users/<int:user_id>/movies', methods=['POST'])
def add_movie(user_id: int):
    movie_title = request.form['title']
    response = requests.get(API_BASE, params={
        "t": movie_title
    })

    if response.ok:
        data = response.json()

        try:
            new_movie = Movie(
                name=data.get('Title'),
                director=data.get('Director'),
                year=data.get('Year'),
                poster_url=data.get('Poster'),
                user_id=user_id
            )

            if data_manager.add_movie(new_movie):
                return redirect(url_for("list_user_movies", user_id=user_id, _external=True)), 302
        except AttributeError:
            return f"A movie with title \"{movie_title}\" doesn't exists.", 404
    abort(400)


@app.route('/users/<int:user_id>/movies/<int:movie_id>/update', methods=['POST'])
def update_movie(user_id: int, movie_id: int):
    new_title = request.form['title']
    try:
        data_manager.update_movie(movie_id, new_title)
        return redirect(url_for("list_user_movies", user_id=user_id, _external=True))
    except AttributeError:
        abort(404)


@app.route('/users/<int:user_id>/movies/<int:movie_id>/delete', methods=['POST'])
def delete_movie(user_id: int, movie_id: int):
    if data_manager.delete_movie(movie_id):
        return redirect(url_for("list_user_movies", user_id=user_id, _external=True))
    abort(404)


@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(host="0.0.0.0", port=5001, debug=True)
