from frappe.website.website_generator import WebsiteGenerator
import frappe
class CrewMember(WebsiteGenerator):
	def before_submit(self):
		self.status= "Completed"
		return



@frappe.whitelist()
def assign_crew(**args):
	for keys, values in args.items():
		frappe.throw(values)

		# user=frappe.get_all("User", filters={"email":values},limit=1)
		# frappe.throw(user)
	
		





	
