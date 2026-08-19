# Copyright (c) 2026, simon  and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Airport(Document):

    def validate(self):
        self.airport_name = f"{self.city} {self.code} {self.country}"