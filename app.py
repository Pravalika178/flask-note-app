from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///notes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(500), nullable=False)


with app.app_context():
    db.create_all()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/notes', methods=['GET'])
def get_notes():
    notes = Note.query.all()

    return jsonify([
        {
            "id": note.id,
            "content": note.content
        }
        for note in notes
    ])


@app.route('/notes', methods=['POST'])
def add_note():
    data = request.get_json()

    note = Note(content=data['content'])

    db.session.add(note)
    db.session.commit()

    return jsonify({
        "message": "Note saved successfully"
    }), 201


if __name__ == '__main__':
    app.run(debug=True)