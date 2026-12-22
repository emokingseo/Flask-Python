from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)

recipes = [
    {
        "id": 1,
        "name": "Борщ",
        "category": "Суп",
        "time": 90,
        "ingredients": "Свёкла, капуста, картофель, морковь, лук, мясо",
        "description": "Классический украинский суп на мясном бульоне.",
    },
    {
        "id": 2,
        "name": "Паста Карбонара",
        "category": "Основное",
        "time": 25,
        "ingredients": "Спагетти, бекон, яйца, пармезан, перец",
        "description": "Итальянская паста с беконом и сливочным соусом.",
    },
    {
        "id": 3,
        "name": "Тирамису",
        "category": "Десерт",
        "time": 40,
        "ingredients": "Маскарпоне, савоярди, кофе, какао, яйца, сахар",
        "description": "Нежный итальянский десерт с кофейным вкусом.",
    },
]

next_id = 4  # счётчик для новых id


@app.route("/")
def index():
    """Главная страница — список всех рецептов с поиском."""
    query = request.args.get("q", "").strip()
    if query:
        filtered = [r for r in recipes if query.lower() in r["name"].lower()]
    else:
        filtered = recipes
    return render_template("index.html", recipes=filtered, query=query)


@app.route("/recipe/<int:recipe_id>")
def view_recipe(recipe_id):
    """Просмотр одного рецепта (Read)."""
    recipe = next((r for r in recipes if r["id"] == recipe_id), None)
    if recipe is None:
        abort(404)
    return render_template("view_recipe.html", recipe=recipe)


@app.route("/add", methods=["GET", "POST"])
def add_recipe():
    """Добавление рецепта (Create) — с отдельным шаблоном."""
    if request.method == "POST":
        global next_id
        new_recipe = {
            "id": next_id,
            "name": request.form.get("name", "").strip(),
            "category": request.form.get("category", "").strip(),
            "time": int(request.form.get("time") or 0),
            "ingredients": request.form.get("ingredients", "").strip(),
            "description": request.form.get("description", "").strip(),
        }
        recipes.append(new_recipe)
        next_id += 1
        return redirect(url_for("index"))
    return render_template("add_recipe.html")


@app.route("/edit/<int:recipe_id>", methods=["GET", "POST"])
def edit_recipe(recipe_id):
    """Редактирование рецепта (Update)."""
    recipe = next((r for r in recipes if r["id"] == recipe_id), None)
    if recipe is None:
        abort(404)

    if request.method == "POST":
        recipe["name"] = request.form.get("name", "").strip()
        recipe["category"] = request.form.get("category", "").strip()
        recipe["time"] = int(request.form.get("time") or 0)
        recipe["ingredients"] = request.form.get("ingredients", "").strip()
        recipe["description"] = request.form.get("description", "").strip()
        return redirect(url_for("view_recipe", recipe_id=recipe_id))

    return render_template("edit_recipe.html", recipe=recipe)


@app.route("/delete/<int:recipe_id>", methods=["POST"])
def delete_recipe(recipe_id):
    """Удаление рецепта (Delete)."""
    global recipes
    recipes = [r for r in recipes if r["id"] != recipe_id]
    return redirect(url_for("index"))


@app.errorhandler(404)
def not_found(error):
    return render_template(
        "base.html",
        content="<h2>404 — Рецепт не найден</h2><p><a href='/'>На главную</a></p>",
    ), 404


if __name__ == "__main__":
    app.run(debug=True)
