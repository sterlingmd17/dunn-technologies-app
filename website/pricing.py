"""Public prices shared by page copy, estimates, and contact preselection."""

PRICING = {
    "per_user": 100,
    "monthly_minimum": 300,
    "hourly": 150,
    "travel_hourly": 75,
    "plan_label": "Managed IT Essentials",
}


def monthly_estimate(users):
    return max(PRICING["monthly_minimum"], users * PRICING["per_user"])
