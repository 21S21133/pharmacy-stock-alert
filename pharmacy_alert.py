# pharmacy stock and expiry alert system
# version 1.0
# this checks every medicine and gives alerts for expiry and low stock

from datetime import date

ALERT_DAYS = 30  # i give an alert if a medicine expires within 30 days


def check_stock(medicines, today):
    alerts = []
    # i go through each medicine one by one
    for med in medicines:
        days_left = (med["expiry"] - today).days
        # first i check the expiry date
        if days_left < 0:
            alerts.append(med["name"] + " - EXPIRED - remove from shelf")
        elif days_left <= ALERT_DAYS:
            alerts.append(med["name"] + " - expires in " + str(days_left) + " days")
        # then i check the stock level
        if med["qty"] < med["reorder_level"]:
            alerts.append(med["name"] + " - LOW STOCK - reorder now")
    return alerts


def main():
    # sample stock list for one branch
    medicines = [
        {"name": "Paracetamol 500mg", "qty": 120, "reorder_level": 50, "expiry": date(2027, 6, 30)},
        {"name": "Amoxicillin 500mg", "qty": 15, "reorder_level": 40, "expiry": date(2027, 1, 10)},
        {"name": "Salbutamol Inhaler", "qty": 60, "reorder_level": 20, "expiry": date(2026, 12, 1)},
        {"name": "Insulin Pen", "qty": 8, "reorder_level": 10, "expiry": date(2026, 12, 28)},
    ]
    today = date.today()
    alerts = check_stock(medicines, today)
    if len(alerts) == 0:
        print("no alerts - all medicines are fine")
    else:
        print("ALERTS FOR", today)
        for a in alerts:
            print("-", a)


main()
