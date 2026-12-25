# pharmacy stock and expiry alert system
# version 1.1
# change request CR-01 - show batch number in every alert and catch wrong quantity
# this checks every medicine and gives alerts for expiry and low stock

from datetime import date

ALERT_DAYS = 30  # i give an alert if a medicine expires within 30 days


def check_stock(medicines, today):
    alerts = []
    # i go through each medicine one by one
    for med in medicines:
        # i add the batch number so staff know which box to pick
        label = med["name"] + " (batch " + med["batch"] + ")"
        # new in 1.1 - a negative quantity means the record is wrong so i skip it
        if med["qty"] < 0:
            alerts.append(label + " - INVALID QUANTITY - check the record")
            continue
        days_left = (med["expiry"] - today).days
        # first i check the expiry date
        if days_left < 0:
            alerts.append(label + " - EXPIRED - remove from shelf")
        elif days_left <= ALERT_DAYS:
            alerts.append(label + " - expires in " + str(days_left) + " days")
        # then i check the stock level
        if med["qty"] < med["reorder_level"]:
            alerts.append(label + " - LOW STOCK - reorder now")
    return alerts


def main():
    # sample stock list for one branch
    medicines = [
        {"name": "Paracetamol 500mg", "batch": "PCM-2241", "qty": 120, "reorder_level": 50, "expiry": date(2027, 6, 30)},
        {"name": "Amoxicillin 500mg", "batch": "AMX-1187", "qty": 15, "reorder_level": 40, "expiry": date(2027, 1, 10)},
        {"name": "Salbutamol Inhaler", "batch": "SAL-0932", "qty": 60, "reorder_level": 20, "expiry": date(2026, 12, 1)},
        {"name": "Insulin Pen", "batch": "INS-5520", "qty": 8, "reorder_level": 10, "expiry": date(2026, 12, 28)},
        {"name": "Omeprazole 20mg", "batch": "OMP-3310", "qty": -5, "reorder_level": 30, "expiry": date(2027, 3, 15)},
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
