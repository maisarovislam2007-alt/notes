from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user
from models import db, Note
from logger import logger

main = Blueprint('main', __name__)

class NoteController:
    """Контроллер для работы с заметками."""

    @staticmethod
    def get_user_notes(user_id):
        """Получить все заметки пользователя."""
        return Note.query.filter_by(user_id=user_id).all()

    @staticmethod
    def add_note(content, user_id):
        """Добавить новую заметку."""
        note = Note(content=content, user_id=user_id)
        db.session.add(note)
        db.session.commit()
        logger.info(f'Добавлена заметка для пользователя {user_id}')

    @staticmethod
    def delete_note(note_id):
        """Удалить заметку."""
        note = Note.query.get(note_id)
        if note:
            db.session.delete(note)
            db.session.commit()
            logger.info(f'Удалена заметка {note_id}')

@main.route('/')
@login_required
def index():
    notes = NoteController.get_user_notes(current_user.id)
    return render_template('index.html', notes=notes, user=current_user)

@main.route('/add', methods=['POST'])
@login_required
def add_note():
    content = request.form.get('content')
    if content:
        NoteController.add_note(content, current_user.id)
    return redirect(url_for('main.index'))

@main.route('/delete/<int:note_id>')
@login_required
def delete_note(note_id):
    NoteController.delete_note(note_id)
    return redirect(url_for('main.index'))