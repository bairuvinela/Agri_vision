
import os

from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    session
)

from dotenv import load_dotenv

from services.crop_service import run_feature1
from services.news_service import fetch_news


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

load_dotenv(os.path.join(BASE_DIR, ".env"))

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY", "change-this-secret")


# Main page
@app.route("/")
def index():
    return render_template("index.html")


# Feature 1: Location-based crop prediction

@app.route("/run-feature1", methods=["POST"])
def run_feature1_api():

    data = request.get_json(silent=True) or {}

    try:
        lat = float(data["latitude"])
        lon = float(data["longitude"])

        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            return jsonify({"error": "Invalid location coordinates"}), 400

        result = run_feature1(lat, lon)

        return jsonify(result)

    except (KeyError, TypeError, ValueError):
        return jsonify({
            "error": "Valid latitude and longitude are required"
        }), 400

    except Exception as e:
        app.logger.exception("Crop prediction failed")
        return jsonify({"error": str(e)}), 500

# Feature 2: Live agriculture news
@app.route("/get_news")
def get_news():

    try:
        articles = fetch_news()

        return jsonify({
            "articles": articles
        })

    except Exception:
        app.logger.exception("News fetching failed")

        return jsonify({
            "error": "No news available"
        }), 503


if __name__ == "__main__":
    app.run(debug=True)
