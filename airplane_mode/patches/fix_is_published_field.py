import frappe


def execute():
    if not frappe.db.has_column("Airplane Flight", "is_published"):
        return

    frappe.db.sql("""
        UPDATE `tabAirplane Flight`
        SET is_published = 0
        WHERE is_published IS NULL
           OR is_published = ''
           OR is_published NOT IN (0, 1)
    """)

    frappe.db.commit()