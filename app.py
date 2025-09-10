from flask import Flask, render_template, request, redirect, url_for
import json, os

app = Flask(__name__)
TASK_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE) as f:
            return json.load(f)
    return {"daily": [], "weekly": [], "reminders": []}

def save_tasks(data):
    with open(TASK_FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.route('/')
def home():
    return render_template("index.html", data=load_tasks())

@app.route('/add/<section>', methods=['POST'])
def add_task(section):
    task = request.form.get('task')
    data = load_tasks()
    if task:
        data[section].append(task)
        save_tasks(data)
    return redirect(url_for('home'))

@app.route('/delete/<section>/<int:index>')
def delete_task(section, index):
    data = load_tasks()
    try:
        del data[section][index]
        save_tasks(data)
    except:
        pass
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
