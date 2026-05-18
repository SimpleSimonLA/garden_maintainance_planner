from datetime import date
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Plant(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, default="")
    care_rules = db.relationship("CareRule", backref="plant", lazy=True, cascade="all, delete-orphan")
    tasks = db.relationship("Task", backref="plant", lazy=True, cascade="all, delete-orphan")


class CareRule(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    plant_id = db.Column(db.Integer, db.ForeignKey("plant.id"), nullable=False)
    action = db.Column(db.String(100), nullable=False)
    interval_days = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text, default="")
    tasks = db.relationship("Task", backref="care_rule", lazy=True, cascade="all, delete-orphan")


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    plant_id = db.Column(db.Integer, db.ForeignKey("plant.id"), nullable=False)
    care_rule_id = db.Column(db.Integer, db.ForeignKey("care_rule.id"), nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    completed_at = db.Column(db.Date, nullable=True)

    @property
    def is_done(self):
        return self.completed_at is not None

    @property
    def is_overdue(self):
        return not self.is_done and self.due_date < date.today()
