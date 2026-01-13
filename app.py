from flask import Flask, render_template, request, redirect, url_for
from config import Config
from models import db, Request
import json
import os

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    os.makedirs("instance", exist_ok=True)
    db.create_all()

@app.route("/")
def index():
    with open("content/site_meta.json", encoding="utf-8") as f:
        meta = json.load(f)
    with open("content/portfolio.json", encoding="utf-8") as f:
        portfolio = json.load(f)

    return render_template("index.html", meta=meta, portfolio=portfolio)

@app.route("/submit", methods=["POST"])
def submit():
    req = Request(
        name=request.form["name"],
        phone=request.form["phone"],
        message=request.form.get("message", "")
    )
    db.session.add(req)
    db.session.commit()
    return redirect(url_for("index"))

@app.route("/admin")
def admin():
    requests = Request.query.order_by(Request.created_at.desc()).all()
    return render_template("admin.html", requests=requests)

if __name__ == "__main__":
    app.run(debug=True)
