from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)


_app = None


def init_app(app):
    global _app
    _app = app
    app.config.setdefault("SQLALCHEMY_DATABASE_URI", "sqlite:///my_database.db")
    app.config.setdefault("SQLALCHEMY_TRACK_MODIFICATIONS", False)
    db.init_app(app)


def init_db():
    if _app is None:
        raise RuntimeError("SQLAlchemy app not initialized")

    with _app.app_context():
        db.create_all()


def check_user_already_in_db(user_email):
    user = db.session.scalar(db.select(User).where(User.email == user_email))
    return user is not None


def insert_new_user(name, email, passwd):
    new_user = User(name=name, email=email, password=passwd)
    db.session.add(new_user)
    db.session.commit()


def auth_user_in_db(email, passwd):
    user = db.session.scalar(
        db.select(User).where(User.email == email, User.password == passwd)
    )
    return user is not None


def get_user_name_by_email(email):
    user_name = db.session.scalar(db.select(User.name).where(User.email == email))
    return user_name or "Guest"
