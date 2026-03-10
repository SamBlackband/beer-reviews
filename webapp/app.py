import os

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for

from src.database.session import SessionLocal, init_db
from src.models.beer import Beer

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-change-me")


@app.before_request
def setup_db():
    app._db_initialized = getattr(app, "_db_initialized", False)
    if not app._db_initialized:
        init_db()
        app._db_initialized = True


@app.route("/health")
def health():
    return {"status": "ok"}, 200


@app.route("/")
def index():
    db = SessionLocal()
    try:
        beers = db.query(Beer).order_by(Beer.date_added.desc()).all()
    finally:
        db.close()
    return render_template("index.html", beers=beers)


@app.route("/beers/add", methods=["GET", "POST"])
def add_beer():
    if request.method == "POST":
        name = request.form["name"].strip()
        brewery = request.form["brewery"].strip()
        style = request.form.get("style", "").strip() or None
        notes = request.form.get("notes", "").strip() or None

        try:
            rating = float(request.form["rating"])
            if not (1.0 <= rating <= 5.0):
                raise ValueError
        except ValueError:
            flash("Rating must be a number between 1 and 5.", "danger")
            return render_template("add.html", form=request.form)

        if not name or not brewery:
            flash("Name and brewery are required.", "danger")
            return render_template("add.html", form=request.form)

        db = SessionLocal()
        try:
            beer = Beer(name=name, brewery=brewery, style=style, rating=rating, notes=notes)
            db.add(beer)
            db.commit()
        finally:
            db.close()

        flash(f'"{name}" added successfully!', "success")
        return redirect(url_for("index"))

    return render_template("add.html", form={})


@app.route("/beers/<int:beer_id>")
def beer_detail(beer_id):
    db = SessionLocal()
    try:
        beer = db.get(Beer, beer_id)
    finally:
        db.close()
    if not beer:
        flash("Beer not found.", "warning")
        return redirect(url_for("index"))
    return render_template("detail.html", beer=beer)


@app.route("/beers/<int:beer_id>/edit", methods=["GET", "POST"])
def edit_beer(beer_id):
    db = SessionLocal()
    try:
        beer = db.get(Beer, beer_id)
        if not beer:
            flash("Beer not found.", "warning")
            return redirect(url_for("index"))

        if request.method == "POST":
            name = request.form["name"].strip()
            brewery = request.form["brewery"].strip()
            style = request.form.get("style", "").strip() or None
            notes = request.form.get("notes", "").strip() or None

            try:
                rating = float(request.form["rating"])
                if not (1.0 <= rating <= 5.0):
                    raise ValueError
            except ValueError:
                flash("Rating must be a number between 1 and 5.", "danger")
                return render_template("edit.html", beer=beer)

            if not name or not brewery:
                flash("Name and brewery are required.", "danger")
                return render_template("edit.html", beer=beer)

            beer.name = name
            beer.brewery = brewery
            beer.style = style
            beer.rating = rating
            beer.notes = notes
            db.commit()
            flash(f'"{name}" updated successfully!', "success")
            return redirect(url_for("beer_detail", beer_id=beer.id))

        return render_template("edit.html", beer=beer)
    finally:
        db.close()


@app.route("/beers/<int:beer_id>/delete", methods=["POST"])
def delete_beer(beer_id):
    db = SessionLocal()
    try:
        beer = db.get(Beer, beer_id)
        if beer:
            name = beer.name
            db.delete(beer)
            db.commit()
            flash(f'"{name}" deleted.', "success")
        else:
            flash("Beer not found.", "warning")
    finally:
        db.close()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
