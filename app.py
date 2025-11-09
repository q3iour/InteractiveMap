from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Example points (replace with DB or API later)
SITES = [
    {"name": "Seoul City Hall", "lat": 37.5663, "lng": 126.9779, "desc": "City Hall"},
    {"name": "N Seoul Tower",   "lat": 37.5512, "lng": 126.9882, "desc": "Observation tower"},
]

def to_geojson(points):
    return {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {"name": p["name"], "desc": p["desc"]},
                "geometry": {"type": "Point", "coordinates": [p["lng"], p["lat"]]},
            }
            for p in points
        ],
    }

@app.route("/")
def home():
    # Renders the map page
    return render_template("map.html", title="Interactive Map")

@app.route("/data")
def data():
    # Serves GeoJSON for Leaflet to load
    return jsonify(to_geojson(SITES))

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("map.html")  # adjust template name if different

if __name__ == "__main__":
    app.run(debug=True)  # used for local dev only
from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")  # your template

if __name__ == "__main__":
    app.run(debug=True)
