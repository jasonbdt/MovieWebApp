"""
Define the database models for users and movies.

This module initializes the SQLAlchemy database instance and provides the
ORM models used by the application. A movie is associated with exactly one
user through a foreign key relationship.
"""
from typing import Self

from flask import jsonify, Response
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class User(db.Model):
    """
    Represent a user of the application.

    This model stores the basic information required to identify a user.
    Each user can be associated with one or more movies.
    """
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)


class Movie(db.Model):
    """
    Represent a movie entry associated with a user.

    This model stores the core metadata of a movie, including its title,
    director, release year, and poster URL. Each movie belongs to exactly
    one user.
    """
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    director = db.Column(db.String(100), nullable=False)
    year = db.Column(db.Integer)
    poster_url = db.Column(db.String(255), nullable=False)

    # Link Movie to User
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    def to_dict(self: Self) -> dict[str, str]:
        return {
            c.name: str(getattr(self, c.name))
            for c in self.__table__.columns
        }

    def to_json(self: Self) -> Response:
        return jsonify(self.to_dict())
