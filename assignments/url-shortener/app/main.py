
from flask import Flask, request
from app.shortener import shorten_url, redirect_to_url, get_stats

app = Flask(__name__)

@app.route("/health")
def health_check():
    return "OK", 200

@app.route("/api/shorten", methods=["POST"])
def api_shorten():
    return shorten_url(request.get_json())

@app.route("/<short_code>")
def redirect_route(short_code):
    return redirect_to_url(short_code)

@app.route("/api/stats/<short_code>")
def stats_route(short_code):
    return get_stats(short_code)
