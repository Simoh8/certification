frappe.ui.form.on('Airline', {
    refresh(frm) {
        // Only add the link if the website field is not empty
        if (frm.doc.website) {
            frm.add_web_link(frm.doc.website, 'Visit Website');
        }
    }
});