import os

from flask import Flask, abort, request, redirect, url_for
from data_manager import DataManager
from models import db, Movie

BASEDIR = os.path.abspath(os.path.dirname(__file__))
DATABASE = f"sqlite:///{os.path.join(BASEDIR, 'data/movies.db')}"


app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

data_manager = DataManager()


@app.route('/')
def home():
    return 'Welcome to MovieWebApp!'

@app.route('/users', methods=['POST'])
def create_user():
    username = request.form['username']
    if data_manager.create_user(username):
        return redirect(url_for('home'))

    abort(400)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run()
