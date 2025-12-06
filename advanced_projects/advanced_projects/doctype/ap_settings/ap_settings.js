// Copyright (c) 2025, Corex and contributors
// For license information, please see license.txt

frappe.ui.form.on('AP Settings', {
	refresh: function(frm) {
		// Add custom buttons or indicators
		if (!frm.doc.setup_completed) {
			frm.dashboard.add_comment('Initial setup not completed. Please select methodologies and save.', 'yellow', true);
		}
		
		// Clean up the enabled_methodologies field on refresh
		if (frm.doc.enabled_methodologies) {
			let cleaned = frm.doc.enabled_methodologies
				.split(',')
				.map(m => m.trim())
				.filter(m => m.length > 0)
				.join(', ');
			
			if (cleaned !== frm.doc.enabled_methodologies) {
				frm.set_value('enabled_methodologies', cleaned);
			}
		}
	},
	
	enabled_methodologies: function(frm) {
		// Clean up trailing commas and empty values immediately
		if (frm.doc.enabled_methodologies) {
			// Split, trim, and filter out empty values
			let methodologies = frm.doc.enabled_methodologies
				.split(',')
				.map(m => m.trim())
				.filter(m => m.length > 0);
			
			// If we have valid methodologies, show them
			if (methodologies.length > 0) {
				// Update the field value without trailing commas
				let cleaned = methodologies.join(', ');
				
				// Only update if different to avoid infinite loop
				if (cleaned !== frm.doc.enabled_methodologies) {
					frm.set_value('enabled_methodologies', cleaned);
				}
				
				// Show confirmation message
				let msg = `<b>Selected Methodologies:</b><ul>`;
				methodologies.forEach(m => {
					msg += `<li>${m}</li>`;
				});
				msg += `</ul>`;
				
				frappe.msgprint({
					title: __('Methodology Selection'),
					message: msg,
					indicator: 'blue'
				});
			}
		}
	}
});
