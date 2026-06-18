from flask import Blueprint, render_template, request, redirect, url_for, flash
from .config import conn, cursor
from .models import *
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required, current_user

auth = Blueprint('auth', __name__)


@auth.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))


@auth.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        firstname = request.form.get("firstname")
        surname = request.form.get("surname")
        email = request.form.get("email").lower()
        password1 = request.form.get("password1")
        password2 = request.form.get("password2")

        sql = "SELECT email FROM users WHERE email=%s"
        val = (email,)
        cursor.execute(sql, val)
        mail = cursor.fetchone()

        # for mail in emails:
        #     if email == mail[0].lower():
        #         flash("Email already exists", category="error")
        #         return redirect(url_for("auth.register"))
        if mail:
            flash("Email already exists", category="error")
        elif password1 != password2:
            flash("Passwords do not match", category="error")
        elif len(password1) < 7:
            flash("Password should be greater than 7 characters", category="error")
        else:
            ##Adding to database
            pass_word = generate_password_hash(password1)
            user = User(firstname=firstname, surname=surname, email=email, password=pass_word)
            if user.register():
                flash("Account created successfully")
                login_user(user, remember=True)
            return redirect(url_for("views.home"))

    return render_template("register.html", user=current_user)

@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        sql = "SELECT firstname, surname, email, password, id FROM users WHERE email=%s"
        val = (email,)
        cursor.execute(sql, val)

        row = cursor.fetchone()

        if row:
            if check_password_hash(row[3], password):
                flash("Logged in successfully", category="success")
                user = User(firstname=row[0], surname=row[1], email=row[2], password=row[3], id=row[4])
                login_user(user, remember=True)
                return redirect(url_for("views.home"))
            else:
                flash("Incorrect Password", category="error")
        else:
            flash("Email does not exist", category="error")
    return render_template("login.html", user=current_user)
