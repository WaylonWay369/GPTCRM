from flask import Flask, jsonify, request, render_template
import json, os

app = Flask(__name__)

DATA_FILE = "households.json"

# ----------------------
# Helper functions
# ----------------------
def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

# ----------------------
# Routes
# ----------------------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/viewer")
def viewer():
    return render_template("viewer.html")

@app.route("/profile")
def profile():
    return render_template("profile.html")

@app.route("/processor")
def processor():
    return render_template("processor.html")

# ----------------------
# API: Get all households
# ----------------------
@app.route("/api/households", methods=["GET"])
def get_households():
    return jsonify(load_data())

# ----------------------
# API: Update single household
# ----------------------
@app.route("/api/households/<household_id>", methods=["PUT"])
def update_household(household_id):
    data = load_data()
    updated = request.get_json()

    found = False
    for i, h in enumerate(data):
        if h["household_id"] == household_id:
            data[i] = updated
            found = True
            break

    if not found:
        return jsonify({"error": "Household not found"}), 404

    save_data(data)
    return jsonify({"status": "success"})

# ----------------------
# API: Add/Process new households (Processor)
# ----------------------
@app.route("/api/households", methods=["POST"])
def add_households():
    new_data = request.get_json()
    data = load_data()
    
    # Merge new households
    existing_ids = {h["household_id"] for h in data}
    for h in new_data:
        if h["household_id"] not in existing_ids:
            data.append(h)

    save_data(data)
    return jsonify({"status": "success", "added": len(new_data)})

# ----------------------
# Run the app
# ----------------------
if __name__ == "__main__":
    app.run(debug=True)
