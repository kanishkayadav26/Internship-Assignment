from flask import Flask, render_template, request, redirect

app = Flask(__name__)

FILE_NAME = "tasks.txt"

def get_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return [task.strip() for task in file.readlines()]
    except FileNotFoundError:
        return []

def save_task(task):
    with open(FILE_NAME, "a") as file:
        file.write(task + "\n")

@app.route("/")
def home():
    tasks = get_tasks()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task")

    if task:
        save_task(task)

    return redirect("/")

@app.route("/delete/<int:index>")
def delete_task(index):
    tasks = get_tasks()

    if 0 <= index < len(tasks):
        tasks.pop(index)

        with open(FILE_NAME, "w") as file:
            for task in tasks:
                file.write(task + "\n")

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)