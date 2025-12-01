from flask import Flask, render_template, jsonify
import requests

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

# =======================
#  WEBSITE ROUTES
# =======================

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/portfolio")
def portfolio():
    return render_template("portfolio.html")

@app.route("/stock-ranks")
def stock_ranks():
    return render_template("stock_ranks.html")

@app.route("/copy-trade")
def copy_trade():
    return render_template("copy_trade.html")

@app.route("/performance")
def performance():
    return render_template("performance.html")

@app.route("/trades")
def trades():
    return render_template("trades.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/subscribes")
def subscribes():
    return render_template("subscribes.html")

@app.route("/login")
def login():
    return "<h1 style='color:white;background:#020617;padding:20px'>Login page (coming soon)</h1>"

@app.route("/open-account")
def open_account():
    return "<h1 style='color:white;background:#020617;padding:20px'>Open Account page (coming soon)</h1>"


# =======================
#   BACKEND API ROUTES
# =======================

@app.route("/api/portfolio")
def api_portfolio():
    try:
        # Boru API → VPS 5055
        url = "http://127.0.0.1:5055/api/ibkr/positions"
        r = requests.get(url, timeout=5)
        return jsonify({"success": True, "positions": r.json()})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5080, debug=False)
