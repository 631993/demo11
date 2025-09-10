import datetime

equipment = {
    "Excavator": "2025-08-15",
    "Crane": "2025-07-20",
    "Concrete Mixer": "2025-09-01"
}

today = datetime.date.today()

for eq, last_service in equipment.items():
    last_service_date = datetime.datetime.strptime(last_service, "%Y-%m-%d").date()
    days_since = (today - last_service_date).days
    if days_since > 30:
        print(f"🔧 {eq} needs servicing (Last service: {last_service_date})")
