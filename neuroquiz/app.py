from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from database.db import init_db, get_db_connection
from database.seed import seed_questions
import os
import random

app = Flask(__name__)
app.secret_key = os.urandom(24)

@app.before_request
def setup():
    if not hasattr(app, '_db_initialized'):
        init_db()
        seed_questions()
        app._db_initialized = True

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/categories')
def categories():
    conn = get_db_connection()
    cats = conn.execute('SELECT * FROM categories ORDER BY name').fetchall()
    conn.close()
    return render_template('categories.html', categories=cats)

@app.route('/levels/<int:category_id>')
def levels(category_id):
    conn = get_db_connection()
    cat = conn.execute('SELECT * FROM categories WHERE id = ?', (category_id,)).fetchone()
    conn.close()
    if not cat:
        return redirect(url_for('categories'))
    return render_template('levels.html', category=cat)

@app.route('/quiz/<int:category_id>/<string:level>')
def quiz(category_id, level):
    if level not in ['easy', 'medium', 'hard']:
        return redirect(url_for('categories'))
    conn = get_db_connection()
    cat = conn.execute('SELECT * FROM categories WHERE id = ?', (category_id,)).fetchone()
    q_count = conn.execute(
        'SELECT COUNT(*) as cnt FROM questions WHERE category_id=? AND difficulty=?',
        (category_id, level)
    ).fetchone()['cnt']
    conn.close()
    if not cat:
        return redirect(url_for('categories'))
    session['quiz_category'] = category_id
    session['quiz_level'] = level
    session['score'] = 0
    session['stage'] = 1
    session['total_questions'] = min(q_count, 50)
    session['asked_ids'] = []
    return render_template('quiz.html', category=cat, level=level, total=session['total_questions'])

@app.route('/api/question')
def get_question():
    category_id = session.get('quiz_category')
    level = session.get('quiz_level')
    asked = session.get('asked_ids', [])
    stage = session.get('stage', 1)
    total = session.get('total_questions', 0)

    if stage > total:
        return jsonify({'done': True, 'score': session.get('score', 0), 'total': total})

    conn = get_db_connection()
    placeholders = ','.join('?' * len(asked)) if asked else '0'
    query = f'''
        SELECT * FROM questions 
        WHERE category_id=? AND difficulty=? AND id NOT IN ({placeholders})
        ORDER BY RANDOM() LIMIT 1
    '''
    params = [category_id, level] + asked if asked else [category_id, level]
    q = conn.execute(query, params).fetchone()
    conn.close()

    if not q:
        return jsonify({'done': True, 'score': session.get('score', 0), 'total': total})

    asked.append(q['id'])
    session['asked_ids'] = asked
    session['current_question_id'] = q['id']
    session['current_answer'] = q['correct_answer']

    options = [q['option_a'], q['option_b'], q['option_c'], q['option_d']]
    shuffled = options[:]
    random.shuffle(shuffled)

    return jsonify({
        'done': False,
        'question': q['question'],
        'options': shuffled,
        'stage': stage,
        'total': total,
        'score': session.get('score', 0)
    })

@app.route('/api/answer', methods=['POST'])
def check_answer():
    data = request.get_json()
    selected = data.get('answer', '').strip()
    correct = session.get('current_answer', '').strip()
    is_correct = selected == correct

    if is_correct:
        session['score'] = session.get('score', 0) + 1

    session['stage'] = session.get('stage', 1) + 1

    conn = get_db_connection()
    q = conn.execute('SELECT explanation FROM questions WHERE id=?', 
                     (session.get('current_question_id'),)).fetchone()
    explanation = q['explanation'] if q else ''
    conn.close()

    return jsonify({
        'correct': is_correct,
        'correct_answer': correct,
        'explanation': explanation,
        'score': session.get('score', 0)
    })

@app.route('/result')
def result():
    score = session.get('score', 0)
    total = session.get('total_questions', 0)
    level = session.get('quiz_level', 'easy')
    category_id = session.get('quiz_category', 1)
    conn = get_db_connection()
    cat = conn.execute('SELECT * FROM categories WHERE id=?', (category_id,)).fetchone()
    conn.close()

    conn = get_db_connection()
    conn.execute(
        'INSERT INTO scores (category_id, difficulty, score, total) VALUES (?,?,?,?)',
        (category_id, level, score, total)
    )
    conn.commit()
    conn.close()

    pct = round((score / total * 100) if total else 0)
    return render_template('result.html', score=score, total=total, pct=pct, level=level, category=cat)

@app.route('/leaderboard')
def leaderboard():
    conn = get_db_connection()
    scores = conn.execute('''
        SELECT s.*, c.name as cat_name, c.icon as cat_icon
        FROM scores s JOIN categories c ON s.category_id = c.id
        ORDER BY s.score DESC, s.created_at DESC LIMIT 20
    ''').fetchall()
    conn.close()
    return render_template('leaderboard.html', scores=scores)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
