// Copyright (c) 2026, simon  and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airplane Ticket", {    
    refresh(frm){
        frm.add_custom_button(__("Assign Seat"), function(){
            // frappe.msgprint("Simon Is DOing It")
            let box =new frappe.ui.Dialog(
                {
                    title:"Assign Seat Number",

                    'fields':[
                        {"fieldname":"seat_number", "fieldtype":"Data", "label":"Seat Number",
}
                    ],
                    primary_action_label:__("assign"),
                    primary_action: function(values){
                        if (values.seat_number){
                            frm.set_value("seat",values.seat_number)
                        }
                        else{
                            frappe.msgprint("Please Assign the seat Number")
                        
                        }
                        box.hide();
                    }
                }
            );
            box.show();
        },__("Action"))
    }
}

)

