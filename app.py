from flask import Flask, jsonify, request

app = Flask(__name__)

# Simple in-memory store for practice
ITEMS = [{"id": 1, "name": "api-gateway", "status": "healthy"}]


@app.get("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.get("/services")
def list_services():
    return jsonify({"services": ITEMS, "count": len(ITEMS)}), 200


@app.post("/services")
def add_service():
    data = request.get_json(silent=True) or {}
    name = data.get("name", "").strip()
    if not name:
        return jsonify({"error": "name is required"}), 400
    item = {"id": len(ITEMS) + 1, "name": name, "status": data.get("status", "healthy")}
    ITEMS.append(item)
    return jsonify(item), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
