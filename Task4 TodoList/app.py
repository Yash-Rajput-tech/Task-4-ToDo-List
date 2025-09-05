from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)

tasks = []
@app.route('/')
def home():
    return render_template("index.html", tasks= tasks)

@app.route('/add', methods= ["POST"])
def add():
    task = request.form.get("task")
    date = request.form.get("date")
    if task:
        tasks.append({"text": task,"date": date, "done": False})
    return redirect(url_for("home"))

@app.route('/delete/<int:task_id>', methods= ["GET", "POST"])
def delete(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for("home"))

@app.route("/complete/<int:task_id>", methods=["POST"])
def complete(task_id):
    if 0 <= task_id < len(tasks):
        tasks[task_id]["done"] = not tasks[task_id]["done"]  # Toggle True/False
    return redirect(url_for("home"))

app.run(debug= True)