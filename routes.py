from flask import Flask, redirect, render_template, request, session, url_for

import sqlite_db as db

app = Flask(__name__)
app.secret_key = "finance-control-demo"


@app.route("/")
def root():
    return render_template("index.html")


@app.route("/login", methods=["POST"])
def login():
    user_email = request.form.get("email")
    user_password = request.form.get("password")

    if not user_email:
        return render_template("index.html", validate="ERROR: Missing email")

    if not user_password:
        return render_template("index.html", validate="ERROR: Missing password")

    if db.auth_user_in_db(user_email, user_password):
        session["user_name"] = db.get_user_name_by_email(user_email)
        return redirect(url_for("dashboard"))

    return render_template("index.html", validate="ERROR: User not found.")


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        user_name = request.form.get("name")
        if not user_name:
            return render_template("signup.html", validate="ERROR: Missing Name")

        user_email = request.form.get("email")
        if not user_email:
            return render_template("signup.html", validate="ERROR: Missing email")

        user_password = request.form.get("password")
        if not user_password:
            return render_template("signup.html", validate="ERROR: Missing password")

        if db.check_user_already_in_db(user_email):
            message = "ERROR: This email already has an account."
            message_class = "error"
        else:
            try:
                db.insert_new_user(user_name, user_email, user_password)
                message = "Your account has been created sucessfully."
                message_class = "success"
            except Exception as e:  # noqa: BLE001
                message = f"ERROR: {e}"
                message_class = "error"
        return render_template(
            "signup.html", validate=message, message_class=message_class
        )

    return render_template("signup.html")


@app.route("/dashboard")
def dashboard():
    user_name = session.get("user_name", "Guest")
    return render_template("dashboard.html", user_name=user_name)
