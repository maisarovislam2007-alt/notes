from flask import Flask
from flask_login import LoginManager
from models import db, User
from auth import auth
from routes import main
from logger import logger

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

app.register_blueprint(auth)
app.register_blueprint(main)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        logger.info('Сервер запущен')
    app.run(debug=True)