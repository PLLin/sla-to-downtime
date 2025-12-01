from flask import Flask, render_template, request

app = Flask(__name__)

def format_downtime(seconds):
    """Formats seconds into a human-readable string."""
    seconds = float(seconds)
    days = int(seconds // (24 * 3600))
    seconds %= (24 * 3600)
    hours = int(seconds // 3600)
    seconds %= 3600
    minutes = int(seconds // 60)
    seconds %= 60

    parts = []
    if days > 0:
        parts.append(f"{days}d")
    if hours > 0:
        parts.append(f"{hours}h")
    if minutes > 0:
        parts.append(f"{minutes}m")
    if seconds > 0 or not parts:
        parts.append(f"{seconds:.2f}s")

    return " ".join(parts)

@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    error = None
    sla = None

    if request.method == "POST":
        try:
            sla_input = request.form.get("sla")
            if not sla_input:
                raise ValueError("Please enter an SLA value.")

            sla = float(sla_input)

            if not (0 <= sla <= 100):
                 raise ValueError("SLA must be between 0 and 100.")

            downtime_percentage = 100 - sla

            # Constants for seconds in each period
            # Year = 365.25 days
            SECONDS_IN_DAY = 24 * 60 * 60
            SECONDS_IN_YEAR = 365.25 * SECONDS_IN_DAY

            # Allowable downtime in seconds per year
            yearly_downtime_seconds = SECONDS_IN_YEAR * (downtime_percentage / 100)

            # Derived periods
            daily_downtime_seconds = yearly_downtime_seconds / 365.25
            weekly_downtime_seconds = daily_downtime_seconds * 7
            monthly_downtime_seconds = daily_downtime_seconds * (365.25 / 12)
            quarterly_downtime_seconds = daily_downtime_seconds * (365.25 / 4)

            results = {
                "daily": format_downtime(daily_downtime_seconds),
                "weekly": format_downtime(weekly_downtime_seconds),
                "monthly": format_downtime(monthly_downtime_seconds),
                "quarterly": format_downtime(quarterly_downtime_seconds),
                "yearly": format_downtime(yearly_downtime_seconds)
            }

        except ValueError as e:
            error = str(e)

    return render_template("index.html", results=results, error=error, sla=sla)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
