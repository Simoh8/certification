# Copyright (c) 2026, simon  and contributors
# For license information, please see license.txt

import frappe
import random
from frappe.model.document import Document


class AirplaneTicket(Document):
	def validate(self):
		self.validate_flight_capacity()

		addons =[]
		obs=set()
		totalz=0
		for i in self.add_ons:
			if i.item not in obs:
				obs.add(i.item)
				addons.append(i)
		self.set("add_ons", addons)
		
		for x in addons:
			totalz+=x.amount
	
		self.total_amount=int(self.flight_price)+totalz

		# seat_char = random.choice("ABCDE")
		# seat_num = str(random.randint(1, 99))

		# seat_number=seat_num+seat_char
		# self.seat=seat_number




	def validate_flight_capacity(self):
			flight = frappe.get_doc("Airplane Flight", self.flight)

			airplane = frappe.get_doc("Airplane", flight.airplane)
			# print("The flight you are using is ",airplane)

			ticket_count = frappe.db.count(
				"Airplane Ticket",
				{
					"flight": self.flight,
					"name": ["!=", self.name]
				}
			)

			if ticket_count >= airplane.capacity:
				frappe.throw(
					f"Cannot create ticket. "
					f"This flight has reached its maximum capacity of "
					f"{airplane.capacity} seats."
				)


	def before_submit(self):
			if self.status!="Boarded":
				frappe.throw("Please make the ticket Boarded")
			else:
				pass

		# def validate(self):
			
		# 	tickets = frappe.get_all("Airplane Ticket", fields=["name"])

		# 	# print("All the tickets are ",tickets)

		# 	for ticket in tickets:
		# 		# print(ticket)
		# 		doc = frappe.get_doc("Airplane Ticket", ticket.name)
		# 		# print(doc)

		# 		if doc.seat:
		# 			continue
		# 		else:

		# 			letters = random.choice("ABCDE")
		# 			numbers =str(random.randint(0,99))
		# 			seat = numbers + letters
		# 		doc.set("seat", seat)

		# 		# doc.save(ignore_permissions=True)

		# 	frappe.db.commit()








