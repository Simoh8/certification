// Copyright (c) 2026, simon  and contributors
// For license information, please see license.txt
frappe.ui.form.on("Crew Member", {
    refresh(frm) {
        frm.add_custom_button(
            "Assign",
            function () {
                assign_crew_to_flight(frm);
            },
            __("Assign Flight")
        );
    },
});


function assign_crew_to_flight(frm){
    frappe.call({
        method:"airplane_mode.airplane_mode.doctype.crew_member.crew_member.assign_crew",
        args:{
             'crew_name': frm.selected_doc.crew_full_name
        },
        callback: function(r){
            console.log(r);
            
        }
    })
}