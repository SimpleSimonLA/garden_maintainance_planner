from datetime import date, timedelta
from flask import Flask, redirect, render_template, request, url_for
from models import CareRule, Plant, Task, db

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///garden.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

with app.app_context():
    db.create_all()

GENERATE_AHEAD_DAYS = 30


def generate_tasks_for_rule(rule: CareRule):
    """Create future tasks for a care rule, avoiding duplicates."""
    today = date.today()
    horizon = today + timedelta(days=GENERATE_AHEAD_DAYS)

    last_done = (
        Task.query.filter_by(care_rule_id=rule.id)
        .filter(Task.completed_at.isnot(None))
        .order_by(Task.completed_at.desc())
        .first()
    )
    start = (last_done.completed_at if last_done else today)

    existing_dates = {
        t.due_date
        for t in Task.query.filter_by(care_rule_id=rule.id).filter(Task.completed_at.is_(None)).all()
    }

    next_due = start + timedelta(days=rule.interval_days)
    while next_due <= horizon:
        if next_due not in existing_dates:
            db.session.add(Task(plant_id=rule.plant_id, care_rule_id=rule.id, due_date=next_due))
        next_due += timedelta(days=rule.interval_days)


# ---------- tasks ----------

@app.route("/")
def index():
    return redirect(url_for("tasks"))


@app.route("/tasks")
def tasks():
    today = date.today()
    open_tasks = (
        Task.query.filter(Task.completed_at.is_(None))
        .order_by(Task.due_date)
        .all()
    )
    return render_template("tasks.html", tasks=open_tasks, today=today)


@app.route("/tasks/history")
def history():
    done_tasks = (
        Task.query.filter(Task.completed_at.isnot(None))
        .order_by(Task.completed_at.desc())
        .all()
    )
    return render_template("history.html", tasks=done_tasks)


@app.route("/tasks/<int:task_id>/complete", methods=["POST"])
def complete_task(task_id):
    task = Task.query.get_or_404(task_id)
    task.completed_at = date.today()
    generate_tasks_for_rule(task.care_rule)
    db.session.commit()
    return redirect(url_for("tasks"))


@app.route("/tasks/generate", methods=["POST"])
def generate_all_tasks():
    for rule in CareRule.query.all():
        generate_tasks_for_rule(rule)
    db.session.commit()
    return redirect(url_for("tasks"))


# ---------- plants ----------

@app.route("/plants")
def plants():
    all_plants = Plant.query.order_by(Plant.name).all()
    return render_template("plants.html", plants=all_plants)


@app.route("/plants/new", methods=["GET", "POST"])
def new_plant():
    if request.method == "POST":
        name = request.form["name"].strip()
        description = request.form.get("description", "").strip()
        if name:
            plant = Plant(name=name, description=description)
            db.session.add(plant)
            db.session.commit()
            return redirect(url_for("plant_detail", plant_id=plant.id))
    return render_template("plant_form.html", plant=None)


@app.route("/plants/<int:plant_id>")
def plant_detail(plant_id):
    plant = Plant.query.get_or_404(plant_id)
    return render_template("plant_detail.html", plant=plant)


@app.route("/plants/<int:plant_id>/edit", methods=["GET", "POST"])
def edit_plant(plant_id):
    plant = Plant.query.get_or_404(plant_id)
    if request.method == "POST":
        plant.name = request.form["name"].strip()
        plant.description = request.form.get("description", "").strip()
        db.session.commit()
        return redirect(url_for("plant_detail", plant_id=plant.id))
    return render_template("plant_form.html", plant=plant)


@app.route("/plants/<int:plant_id>/delete", methods=["POST"])
def delete_plant(plant_id):
    plant = Plant.query.get_or_404(plant_id)
    db.session.delete(plant)
    db.session.commit()
    return redirect(url_for("plants"))


# ---------- care rules ----------

@app.route("/plants/<int:plant_id>/rules/new", methods=["POST"])
def add_rule(plant_id):
    plant = Plant.query.get_or_404(plant_id)
    action = request.form["action"].strip()
    interval_days = int(request.form["interval_days"])
    notes = request.form.get("notes", "").strip()
    if action and interval_days > 0:
        rule = CareRule(plant_id=plant.id, action=action, interval_days=interval_days, notes=notes)
        db.session.add(rule)
        db.session.flush()
        generate_tasks_for_rule(rule)
        db.session.commit()
    return redirect(url_for("plant_detail", plant_id=plant_id))


@app.route("/plants/<int:plant_id>/rules/<int:rule_id>/delete", methods=["POST"])
def delete_rule(plant_id, rule_id):
    rule = CareRule.query.get_or_404(rule_id)
    db.session.delete(rule)
    db.session.commit()
    return redirect(url_for("plant_detail", plant_id=plant_id))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
