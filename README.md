# Pharmacy Stock and Expiry Alert System

A small Python program for a pharmacy chain. It checks each medicine in stock and gives an alert when:

- the medicine expires within 30 days, or has already expired (REQ-01)
- the quantity is below the reorder level (REQ-02)

## How to run

Python 3.8 or newer. No extra packages are needed.

    python pharmacy_alert.py

## Version history

| Version | Change |
|---|---|
| v1.0 | First version: expiry alert and low stock alert |
| v1.1 | Change request CR-01: batch number shown in every alert; records with a negative quantity are flagged as invalid and skipped |
