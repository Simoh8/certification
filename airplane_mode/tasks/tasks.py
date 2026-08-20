import frappe


def send_rent_reminders():
    tenants = frappe.get_all(
        "Airport Shop Lease Contract",
        fields=["name","rent_amount", "tenant"]
    )
    shop_global= frappe.get_single("Shop Defaults" )

    if shop_global.enable_rent_reminders:
    
        for i in tenants:
            tenant= frappe.get_doc("Airport Shop Tenant",i.tenant )
            print("workig ", [tenant.email])
            rent_amount=shop_global.get("default_rent_amount")  or i.rent_amount

            frappe.sendmail(
                recipients=[tenant.email],
                subject="Monthly Rent Payment Reminder",
                message=f"""
                <p>Dear {tenant.tenantcompany_name},</p>

                    <p>This is a reminder that your monthly rent payment of
                    <strong>{rent_amount}</strong> is due.</p>

                    <p>Please ensure that the rent is paid on time to avoid
                    any penalties or issues with your lease.</p>

                    <p>Thank you.</p>
                
                
                """
            )

            print(f"Email queued successfully for: {tenant.email}")

        else:
            return

        