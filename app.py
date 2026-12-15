from flask import Flask, render_template, request, jsonify

from services.crop_service import fetch_crop_data

from services.price_analysis import (
    process_prices,
    calculate_trend
)

from services.news_service import fetch_news

app = Flask(__name__)

# HOME PAGE
@app.route("/")
def home():

    return render_template("index.html")

# LIVE CROP PRICE

@app.route("/live_crop_price")
def live_crop_price():

    crop = request.args.get("crop", "").strip()

    if not crop:
        return jsonify({
            "error": "Please enter crop name"
        }), 400

    try:
        records = fetch_crop_data(crop)

        if not records:
            return jsonify({
                "error": "No market records found for this crop"
            }), 404

        prices = process_prices(records)

        trend = calculate_trend(records)

        return jsonify({
            "min": round(prices["min"], 2),
            "max": round(prices["max"], 2),
            "modal": round(prices["modal"], 2),
            "trend": trend
        })

    except RuntimeError as e:
        print("Market API Error:", e)

        return jsonify({
            "error": str(e)
        }), 504

# AGRICULTURE NEWS
@app.route("/get_news")
def get_news():

    articles = fetch_news()

    if not articles:
        return jsonify({
            "error": "No news available"
        }), 503

    return jsonify({
        "articles": articles
    })

# RUN APPLICATION
if __name__ == "__main__":

    app.run(debug=True)