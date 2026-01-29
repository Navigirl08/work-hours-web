from flask import Flask, render_template, request
from datetime import datetime, timedelta

app = Flask(__name__)

entries = []
total_minutes = 0

@app.route("/", methods=["GET", "POST"])
def index():
    global total_minutes

    if request.method == "POST":
        try:
            date = request.form["date"]
            start_time = request.form["start"]
            end_time = request.form["end"]
            rate = float(request.form["rate"])

            start_dt = datetime.strptime(f"{date} {start_time}", "%Y-%m-%d %H:%M")
            end_dt = datetime.strptime(f"{date} {end_time}", "%Y-%m-%d %H:%M")

            if end_dt < start_dt:
                end_dt += timedelta(days=1)

            minutes = (end_dt - start_dt).seconds / 60
            hours = minutes / 60
            total_minutes += minutes

            entries.append({
                "date": date,
                "start": start_time,
                "end": end_time,
                "hours": round(hours, 2)
            })

        except ValueError:
            pass

    total_hours = total_minutes / 60
    total_pay = 0
    if request.form.get("rate"):
        total_pay = total_hours * float(request.form["rate"])

    return render_template(
        "index.html",
        entries=entries,
        total_hours=round(total_hours, 2),
        total_pay=round(total_pay, 2),
        entry_count=len(entries)
    )

if __name__ == "__main__":
    app.run(debug=True)