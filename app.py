from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Base de datos temporal en memoria
books = [
    {"id": 1, "title": "Cien años de soledad", "author": "Gabriel García Márquez", "year": 1967},
    {"id": 2, "title": "Don Quijote de la Mancha", "author": "Miguel de Cervantes", "year": 1605},
]

def get_next_id():
    if not books:
        return 1
    return max(book["id"] for book in books) + 1

def find_book(book_id):
    return next((book for book in books if book["id"] == book_id), None)

@app.route("/")
def index():
    return render_template("index.html", books=books)

@app.route("/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        year = request.form.get("year", "").strip()

        if title and author and year.isdigit():
            books.append({
                "id": get_next_id(),
                "title": title,
                "author": author,
                "year": int(year)
            })
            return redirect(url_for("index"))

        error = "Completa todos los campos correctamente."
        return render_template("add.html", error=error)

    return render_template("add.html")

@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit_book(book_id):
    book = find_book(book_id)
    if not book:
        return "Libro no encontrado", 404

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        year = request.form.get("year", "").strip()

        if title and author and year.isdigit():
            book["title"] = title
            book["author"] = author
            book["year"] = int(year)
            return redirect(url_for("index"))

        error = "Completa todos los campos correctamente."
        return render_template("edit.html", book=book, error=error)

    return render_template("edit.html", book=book)

@app.route("/delete/<int:book_id>", methods=["GET", "POST"])
def delete_book(book_id):
    book = find_book(book_id)
    if not book:
        return "Libro no encontrado", 404

    if request.method == "POST":
        books.remove(book)
        return redirect(url_for("index"))

    return render_template("confirm_delete.html", book=book)

@app.route("/search")
def search():
    query = request.args.get("q", "").strip().lower()

    if query:
        results = [
            book for book in books
            if query in book["title"].lower() or query in book["author"].lower()
        ]
    else:
        results = []

    return render_template("search.html", results=results, query=query)

if __name__ == "__main__":
    app.run(debug=True)