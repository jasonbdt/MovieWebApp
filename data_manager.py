from typing import Self, Optional

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.sql.expression import select

from models import db, User, Movie


class DataManager:
    def create_user(self: Self, name: str) -> Optional[User]:
        try:
            new_user = User(name=name)
            db.session.add(new_user)
            db.session.commit()
            db.session.refresh(new_user)

            return new_user
        except SQLAlchemyError:
            print("An unexpected error occurred during user creation.")

    def get_users(self: Self) -> Optional[User]:
        try:
            return db.session.execute(select(User)).all()
        except SQLAlchemyError:
            print("An unexpected error occurred when trying to get all users.")

    def get_movies(self: Self, user_id: int):
        statement = select(Movie).where(
            Movie.user_id == user_id
        )

        try:
            return db.session.execute(statement).all()
        except SQLAlchemyError:
            print("An unexpected error occurred when trying to get movies")

    def add_movie(self: Self, movie: Movie) -> Optional[Movie]:
        try:
            db.session.add(movie)
            db.session.commit()
            db.session.refresh(movie)

            return movie
        except SQLAlchemyError:
            print("An unexpected error occurred when adding a new movie")
            return None

    def update_movie(self: Self, movie_id: int, new_title: str) -> Optional[Movie]:
        try:
            statement = select(Movie).where(
                Movie.id == movie_id
            )

            movie = db.session.scalars(statement).one()
            movie.name = new_title

            db.session.commit()
            db.session.refresh(movie)

            return movie
        except SQLAlchemyError:
            print("An unexpected error occurred during movie update.")
            return None

    def delete_movie(self: Self, movie_id: int) -> bool:
        try:
            movie = db.session.get(Movie, movie_id)

            db.session.delete(movie)
            db.session.commit()
            return True
        except SQLAlchemyError:
            print("An unexpected error occurred during movie deletion.")
            return False
