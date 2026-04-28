from flask import render_template, request, redirect
from models import db, Recipe

def routes(app):

    @app.route("/")
    def index():
        recipes = Recipe.query.all()
        return render_template("index.html", recipes=recipes)

    @app.route("/add", methods=["POST"])
    def add():
        title = request.form["title"]
        description = request.form["description"]
        recipe = Recipe(title=title, description=description)
        db.session.add(recipe)
        db.session.commit()
        return redirect("/")

    @app.route("/delete/<int:id>")
    def delete(id):
        recipe = Recipe.query.get(id)
        db.session.delete(recipe)
        db.session.commit()
        return redirect("/")