# app/shortener.py

import datetime
from flask import jsonify, redirect
from app.storage import url_store, store_lock
from app.utils import is_valid_url, generate_short_code

BASE_URL = "http://localhost:5000"

def shorten_url(data):
    original_url = data.get("url")
    if not original_url or not is_valid_url(original_url):
        return jsonify({"error": "Invalid URL"}), 400

    short_code = generate_short_code()

    with store_lock:
        while short_code in url_store:
            short_code = generate_short_code()
        url_store[short_code] = {
            "url": original_url,
            "clicks": 0,
            "created_at": datetime.datetime.utcnow().isoformat()
        }

    return jsonify({
        "short_code": short_code,
        "short_url": f"{BASE_URL}/{short_code}"
    }), 201

def redirect_to_url(short_code):
    with store_lock:
        entry = url_store.get(short_code)
        if not entry:
            return jsonify({"error": "Short code not found"}), 404
        entry["clicks"] += 1
        return redirect(entry["url"])

def get_stats(short_code):
    with store_lock:
        entry = url_store.get(short_code)
        if not entry:
            return jsonify({"error": "Short code not found"}), 404
        return jsonify({
            "url": entry["url"],
            "clicks": entry["clicks"],
            "created_at": entry["created_at"]
        })
