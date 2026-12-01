from flask import Flask, render_template, request, redirect, url_for
from storage import get_products, add_product, delete_product, add_journal_entry, get_journal_entries

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Glow Guide 🌸</title>

        <style>
            body {
                background-color: #FFF0F5;
                font-family: Arial, sans-serif;
                text-align: center;
                margin: 0;
                color: #9B3D68;
            }

            header {
                background-color: #F8BBD0;
                padding: 45px;
            }

            h1 {
                color: #C2185B;
                font-size: 45px;
            }

            h2 {
                color: #D94F91;
            }

            .container {
                padding: 45px 20px;
            }

            .card {
                background-color: white;
                border-radius: 20px;
                padding: 30px;
                max-width: 450px;
                margin: 25px auto;
                box-shadow: 0 5px 15px #F5C6D8;
            }

            .button {
                display: inline-block;
                background-color: #E75480;
                color: white;
                padding: 15px 25px;
                border-radius: 25px;
                text-decoration: none;
                margin-top: 15px;
                font-weight: bold;
            }

            .button:hover {
                background-color: #C2185B;
            }
        </style>
    </head>

    <body>
        <header>
            <h1>🌸 Glow Guide 💗</h1>
            <p>Your Personalized Skincare Routine Tracker</p>
        </header>

        <div class="container">
            <div class="card">
                <h2>Welcome to Your Glow Journey! ✨</h2>
                <p>
                    Your skincare bestie is here to help
                    you stay organized and consistent!
                </p>
                <p>
                    Track your products, build routines,
                    and keep your skin glowing.
                </p>
                <a class="button" href="#features">
                    Let's Get Glowing!
                </a>
            </div>

            <div class="card" id="features">
                <h2>💕 Coming Soon!</h2>
                <p>☀️ Morning Skincare Routines</p>
                <p>🌙 Nighttime Skincare Routines</p>
                <p>🧴 Skincare Product Tracker</p>
                <p>✨ Skincare Progress Journal</p>
            </div>
        </div>
    </body>
    </html>
    """

@app.route("/products", methods=["GET", "POST"])
def products():
    if request.method == "POST":
        name = request.form.get("name", "")
        brand = request.form.get("brand", "")
        expiration_date = request.form.get("expiration_date", "")
        if name and brand and expiration_date:
            add_product(name, brand, expiration_date)
        return redirect(url_for("products"))

    return render_template("products.html", products=get_products())

# add remove route
@app.route("/products/delete/<int:product_id>", methods=["POST"])
def remove_product(product_id):
    delete_product(product_id)
    return redirect(url_for("products"))

# create and open journal route
@app.route("/journal", methods=["GET", "POST"])
def journal():
    if request.method == "POST":
        entry_date = request.form.get("entry_date", "").strip()
        skin_concerns = request.form.get("skin_concerns", "").strip()
        observations = request.form.get("observations", "").strip()
        if entry_date and skin_concerns and observations:
            add_journal_entry(entry_date, skin_concerns, observations)
        return redirect(url_for("journal"))

    return render_template("journal.html", entries=get_journal_entries())

if __name__ == "__main__":
    app.run(debug=True)
