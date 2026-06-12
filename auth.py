from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User
from logger import logger

auth = Blueprint('auth', __name__)

class AuthController:
    """Контроллер аутентификации пользователей."""

    @staticmethod
    def register_user(username, password):
        """Регистрация нового пользователя."""
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            return False, 'Пользователь уже существует'

        hashed_password = generate_password_hash(password)
        new_user = User(username=username, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        logger.info(f'Новый пользователь зарегистрирован: {username}')
        return True, 'Успешно'

    @staticmethod
    def login_user_check(username, password):
        """Проверка данных при входе."""
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            logger.info(f'Пользователь вошёл: {username}')
            return True
        logger.warning(f'Неудачная попытка входа: {username}')
        return False

@auth.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        success, message = AuthController.register_user(username, password)
        if success:
            return redirect(url_for('auth.login'))
        flash(message)
    return render_template('register.html')

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if AuthController.login_user_check(username, password):
            return redirect(url_for('main.index'))
        flash('Неверный логин или пароль')
    return render_template('login.html')

@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))