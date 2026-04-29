from flask import Flask, request, redirect, url_for

app = Flask(__name__)

tasks = []

@app.route('/')
def index():
    return '''
    <h1>Todo App</h1>
    <form action="/add" method="post">
        <input name="task">
        <input type="submit">
    </form>
    <ul>
        {}
    </ul>
    '''.format("".join(f"<li>{t} <a href='/delete/{i}'>Delete</a></li>" for i, t in enumerate(tasks)))

@app.route('/add', methods=['POST'])
def add():
    task = request.form['task']
    tasks.append(task)
    return redirect(url_for('index'))

@app.route('/delete/<int:index>')
def delete(index):
    tasks.pop(index)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
