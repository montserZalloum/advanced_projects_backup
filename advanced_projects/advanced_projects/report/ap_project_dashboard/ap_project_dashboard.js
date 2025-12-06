// Copyright (c) 2025, Corex and contributors
// For license information, please see license.txt

frappe.query_reports["AP Project Dashboard"] = {
	"filters": [
		{
			"fieldname": "status",
			"label": __("Status"),
			"fieldtype": "Select",
			"options": ["", "Planning", "In Progress", "On Hold", "Completed", "Cancelled"],
			"default": ""
		},
		{
			"fieldname": "methodology",
			"label": __("Methodology"),
			"fieldtype": "Select",
			"options": ["", "Agile", "Waterfall", "Lean", "Hybrid"],
			"default": ""
		},
		{
			"fieldname": "project_manager",
			"label": __("Project Manager"),
			"fieldtype": "Link",
			"options": "User"
		}
	],
	
	"formatter": function(value, row, column, data, default_formatter) {
		value = default_formatter(value, row, column, data);
		
		// Color code variance
		if (column.fieldname == "variance" && data && data.variance) {
			if (data.variance > 0) {
				value = `<span style="color: green;">${value}</span>`;
			} else if (data.variance < 0) {
				value = `<span style="color: red;">${value}</span>`;
			}
		}
		
		// Color code progress
		if (column.fieldname == "progress_percentage" && data) {
			let progress = data.progress_percentage || 0;
			let color = progress >= 75 ? 'green' : progress >= 50 ? 'orange' : progress >= 25 ? 'yellow' : 'red';
			value = `<span style="color: ${color}; font-weight: bold;">${value}</span>`;
		}
		
		return value;
	}
};
