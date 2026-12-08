from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
_jobs = load("data/jobs.json")

@app.get("/jobs")
def jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    fresher_only = request.args.get("fresher_only", "true").lower() != "false"
    return jsonify(search(_jobs, city=city, role_contains=q, fresher_only=fresher_only))

if __name__ == "__main__":
    app.run(debug=True)
