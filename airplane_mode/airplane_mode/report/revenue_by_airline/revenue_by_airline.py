import frappe
from frappe import _


def execute(filters=None):
    columns = get_columns()
    data = get_data()

    chart = get_chart(data)
    report_summary = get_report_summary(data)

    return columns, data, None, chart, report_summary


def get_columns():
    return [
        {
            "label": _("Airline"),
            "fieldname": "airline",
            "fieldtype": "Link",
            "options": "Airline",
            "width": 200,
        },
        {
            "label": _("Revenue"),
            "fieldname": "revenue",
            "fieldtype": "Currency",
            "width": 150,
        },
    ]


def get_data():
    airlines = frappe.get_all(
        "Airline",
        fields=["name"]
    )

    revenue = {
        airline.name: 0
        for airline in airlines
    }

    airplanes = frappe.get_all(
        "Airplane",
        fields=["name", "airline"]
    )

    # Map airplane -> airline
    airplane_airline = {
        airplane.name: airplane.airline
        for airplane in airplanes
    }

    # Get all flights
    flights = frappe.get_all(
        "Airplane Flight",
        fields=["name", "airplane"]
    )

    flight_airplane = {
        flight.name: flight.airplane
        for flight in flights
    }

    tickets = frappe.get_all(
        "Airplane Ticket",
        filters={"docstatus":1},
        fields=["flight", "total_amount"]
    )


    for ticket in tickets:
        airplane = flight_airplane.get(ticket.flight)

        if not airplane:
            continue

        airline = airplane_airline.get(airplane)

        if not airline:
            continue

        revenue[airline] += ticket.total_amount or 0

    data = [
        {
            "airline": airline,
            "revenue": amount
        }
        for airline, amount in revenue.items()
    ]

    return data


def get_chart(data):
    return {
        "data": {
            "labels": [row["airline"] for row in data],
            "datasets": [
                {
                    "name": _("Revenue"),
                    "values": [row["revenue"] for row in data]
                }
            ]
        },
        "type": "donut"
    }


def get_report_summary(data):
    total_revenue = sum(
        row["revenue"] or 0
        for row in data
    )

    return [
        {
            "value": total_revenue,
            "indicator": "Green",
            "label": _("Total Revenue"),
            "datatype": "Currency"
        }
    ]