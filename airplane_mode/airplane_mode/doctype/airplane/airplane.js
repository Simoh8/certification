// Copyright (c) 2026, simon  and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airplane", {
    refresh(frm) {

        const correct_role= frappe.user_role.includes("Airport Authority Personnel")


        frm.toggle_display("initial_audit_completed", correct_role)
        frm.toggle_enable("initial_audit_completed", correct_role)


    }
});



