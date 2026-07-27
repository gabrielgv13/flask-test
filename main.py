from routes import app
from sqlite_db import init_app, init_db

init_app(app)
init_db()


def main():
    app.run()


if __name__ == "__main__":
    main()
