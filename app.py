import os
import xml.etree.ElementTree as ET
from datetime import datetime
import requests
from flask import Flask, render_template, jsonify

app = Flask(__name__)

RSS_URL = "https://docs.cloud.google.com/feeds/bigquery-release-notes.xml"

NAMESPACES = {
    "atom": "http://www.w3.org/2005/Atom",
}


def parse_rss():
    try:
        resp = requests.get(RSS_URL, timeout=15)
        resp.raise_for_status()
        root = ET.fromstring(resp.content)

        entries = []
        for entry in root.findall("atom:entry", NAMESPACES):
            title = entry.find("atom:title", NAMESPACES)
            link_el = entry.find("atom:link", NAMESPACES)
            updated = entry.find("atom:updated", NAMESPACES)
            content = entry.find("atom:content", NAMESPACES)

            entries.append(
                {
                    "title": (title.text or "").strip() if title is not None else "",
                    "url": link_el.get("href", "") if link_el is not None else "",
                    "updated": (updated.text or "").strip() if updated is not None else "",
                    "content": (content.text or "").strip() if content is not None else "",
                }
            )

        return entries
    except Exception as e:
        return {"error": str(e)}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/refresh")
def refresh():
    result = parse_rss()
    if isinstance(result, dict) and "error" in result:
        return jsonify({"error": result["error"]}), 500
    return jsonify({"entries": result})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8520, debug=True)
