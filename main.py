import sqlite3
from flask import Flask, jsonify, render_template

app = Flask(__name__)


def conectar():
    conn = sqlite3.connect('banco.db')
    conn.row_factory = sqlite3.Row
    return conn


with conectar() as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            categoria TEXT NOT NULL,
            concluida INTEGER DEFAULT 0
        )
    """)


@app.route('/')
def pagina_inicial():
    return render_template('index.html')


@app.route('/tarefas')
def listar():
    with conectar() as conn:
        linhas = conn.execute('SELECT * FROM tarefas ORDER BY id DESC').fetchall()
        return jsonify([
            {
                'id': i['id'],
                'titulo': i['titulo'],
                'categoria': i['categoria'],
                'concluida': bool(i['concluida']),
            }
            for i in linhas
        ])


@app.route('/tarefas/nova/<categoria>/<titulo>')
def criar(categoria, titulo):
    with conectar() as conn:
        cursor = conn.execute(
            'INSERT INTO tarefas (titulo, categoria, concluida) VALUES (?, ?, 0)',
            (titulo, categoria),
        )
        novo_id = cursor.lastrowid
    return jsonify({'mensagem': 'Salvo!', 'id': novo_id})


@app.route('/tarefas/concluir/<int:id>')
def concluir(id):
    with conectar() as conn:
        conn.execute('UPDATE tarefas SET concluida = 1 WHERE id = ?', (id,))
    return jsonify({'mensagem': 'Atualizado!'})


@app.route('/tarefas/apagar/<int:id>')
def apagar(id):
    with conectar() as conn:
        conn.execute('DELETE FROM tarefas WHERE id = ?', (id,))
    return jsonify({'mensagem': 'Apagado!'})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
