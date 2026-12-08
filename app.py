from flask import Flask, render_template, abort
from animals import animals

app = Flask(__name__)

@app.route("/")
def index():
    """Home page – list all animals."""
    animal_list = sorted(
        [(slug, data["title"]) for slug, data in animals.items()],
        key=lambda x: x[1]
    )
    return render_template("index.html", animals=animal_list)

@app.route("/animals/<slug>")
def animal_page(slug):
    """Show a single animal page."""
    animal = animals.get(slug)
    if not animal:
        abort(404)
    return render_template("animal.html", animal=animal)

if __name__ == "__main__":
    # Run in debug mode during development.
    app.run(host="0.0.0.0", port=5000, debug=True)
