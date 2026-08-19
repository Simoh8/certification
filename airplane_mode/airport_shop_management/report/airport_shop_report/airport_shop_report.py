# Copyright (c) 2026, simon and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def execute(filters: dict | None = None):
    columns = get_columns()
    data = get_data()

    return columns, data


def execute_snapshot_report(filters: dict | None = None):
    from frappe.database.duckdb.database import get_latest_sync

    columns = get_columns()
    data = get_data()

    return columns, data


def get_columns() -> list[dict]:
    return [
        {
            "label": _("Airport"),
            "fieldname": "airport",
            "fieldtype": "Link",
            "options": "Airport",
        },
        {
            "label": _("Total Shops"),
            "fieldname": "total_shops",
            "fieldtype": "Int",
        },
        {
            "label": _("Available for Lease"),
            "fieldname": "available_for_lease",
            "fieldtype": "Int",
        },
        {
            "label": _("Occupied"),
            "fieldname": "occupied",
            "fieldtype": "Int",
        },
        {
            "label": _("Under Maintenance"),
            "fieldname": "under_maintenance",
            "fieldtype": "Int",
        },
        {
            "label": _("Reserved"),
            "fieldname": "reserved",
            "fieldtype": "Int",
        },
    ]


def get_data() -> list[dict]:

    airports = frappe.get_all(
        "Airport",
        fields=["name"]
    )

    shops = frappe.get_all(
        "Airport Shop",
        fields=["airport", "status"]
    )

    data = []

    for airport in airports:

        airport_shops = [
            shop for shop in shops
            if shop.airport == airport.name
        ]

        total_shops = len(airport_shops)

        available_for_lease = sum(
            1 for shop in airport_shops
            if shop.status == "Vacant"
        )
        occupied = sum(
            1 for shop in airport_shops
            if shop.status == "Occupied"
        )
        under_maintenance = sum(
            1 for shop in airport_shops
            if shop.status == "Under Maintenance"
        )
        reserved = sum(
            1 for shop in airport_shops
            if shop.status == "Reserved"
        )


        data.append({
            "airport": airport.name,
            "total_shops": total_shops,
            "available_for_lease": available_for_lease,
            "occupied": occupied,
            "under_maintenance": under_maintenance,
            "reserved": reserved,
        })

    return data