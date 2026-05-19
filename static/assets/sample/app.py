# app.py

from flask import Flask, render_template, request
from trip_planner import plan_trip

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    trip = None
    if request.method == "POST":
        destination = request.form["destination"]
        days = int(request.form["days"])
        budget = request.form["budget"]
        travel_type = request.form["travel_type"]

        trip = plan_trip(destination, days, budget, travel_type)

    return render_template("index.html", trip=trip)

if __name__ == "__main__":
    app.run(debug=True)
