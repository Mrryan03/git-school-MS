from flask import Flask 
from flask_login import LoginManager
from .config import cursor
from .models import User

def create_app():

    app = Flask(__name__)
    app.config["SECRET_KEY"] = "1234 1234"

 
    from .views import views
    from .auth import auth
    

    app.register_blueprint(views)
    app.register_blueprint(auth)

    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        cursor.execute("SELECT firstname, surname, email, password, id FROM users WHERE id=%s", (id,))
        row = cursor.fetchone()
        if row:
            return User(firstname=row[0], surname=row[1], email=row[2], password=row[3], id=row[4])

    return app
