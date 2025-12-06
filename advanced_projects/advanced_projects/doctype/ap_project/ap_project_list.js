// Copyright (c) 2025, Corex and contributors
// For license information, please see license.txt

frappe.listview_settings['AP Project'] = {
	add_fields: ['status', 'project_manager', 'progress_percentage', 'methodology', 'start_date', 'end_date'],
	
	get_indicator: function(doc) {
		// Color indicators based on project status
		const status_colors = {
			'Planning': 'blue',
			'In Progress': 'orange',
			'On Hold': 'yellow',
			'Completed': 'green',
			'Cancelled': 'red'
		};
		
		return [__(doc.status), status_colors[doc.status] || 'gray', 'status,=,' + doc.status];
	},
	
	onload: function(listview) {
		// Add custom buttons to list view
		listview.page.add_inner_button(__('Project Dashboard Report'), function() {
			frappe.set_route('query-report', 'AP Project Dashboard');
		});
		
		listview.page.add_inner_button(__('Create Project'), function() {
			frappe.new_doc('AP Project');
		});
	},
	
	formatters: {
		progress_percentage: function(value) {
			if (value == null) return '';
			
			// Color based on progress
			let color = 'red';
			if (value >= 75) color = 'green';
			else if (value >= 50) color = 'orange';
			else if (value >= 25) color = 'yellow';
			
			return `<div style="display: flex; align-items: center; gap: 8px;">
				<div style="flex: 1; background: #f0f0f0; border-radius: 4px; height: 20px; overflow: hidden;">
					<div style="background: ${color}; height: 100%; width: ${value}%; transition: width 0.3s;"></div>
				</div>
				<span style="font-weight: bold; min-width: 45px;">${value}%</span>
			</div>`;
		}
	}
};
