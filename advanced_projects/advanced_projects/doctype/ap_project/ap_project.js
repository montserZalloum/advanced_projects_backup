// Copyright (c) 2025, Corex and contributors
// For license information, please see license.txt

frappe.ui.form.on('AP Project', {
	refresh: function(frm) {
		// Add custom buttons
		if (!frm.is_new()) {
			frm.add_custom_button(__('View Dashboard'), function() {
				show_project_dashboard(frm);
			});
			
			// Add methodology-specific buttons
			if (frm.doc.methodology === 'Agile') {
				frm.add_custom_button(__('Create Sprint'), function() {
					frappe.new_doc('AP Sprint', {
						project: frm.doc.name
					});
				}, __('Agile'));
				
				frm.add_custom_button(__('View Burndown'), function() {
					frappe.msgprint('Sprint burndown chart - coming soon!');
				}, __('Agile'));
			}
			
			if (frm.doc.methodology === 'Waterfall') {
				frm.add_custom_button(__('Create Phase'), function() {
					frappe.new_doc('AP Phase', {
						project: frm.doc.name
					});
				}, __('Waterfall'));
				
				frm.add_custom_button(__('View Gantt'), function() {
					frappe.set_route('List', 'AP Gantt Task', {project: frm.doc.name});
				}, __('Waterfall'));
			}
			
			if (frm.doc.methodology === 'Lean') {
				frm.add_custom_button(__('Open Kanban'), function() {
					frappe.set_route('List', 'AP Kanban Card', {project: frm.doc.name});
				}, __('Lean'));
			}
			
			// Common buttons
			frm.add_custom_button(__('Log Risk'), function() {
				frappe.new_doc('AP Risk Register', {
					project: frm.doc.name
				});
			}, __('PMI-PMP'));
			
			frm.add_custom_button(__('Log Issue'), function() {
				frappe.new_doc('AP Issue Log', {
					project: frm.doc.name
				});
			}, __('PMI-PMP'));
		}
		
		// Show progress indicator
		if (frm.doc.progress_percentage !== undefined) {
			show_progress_bar(frm);
		}
	}
});

function show_progress_bar(frm) {
	let progress = frm.doc.progress_percentage || 0;
	let color = progress >= 75 ? 'green' : progress >= 50 ? 'orange' : progress >= 25 ? 'yellow' : 'red';
	
	frm.dashboard.add_indicator(__('Progress: {0}%', [progress]), color);
}

function show_project_dashboard(frm) {
	// Create a dialog with project overview
	let d = new frappe.ui.Dialog({
		title: __('Project Dashboard: {0}', [frm.doc.project_name]),
		size: 'large',
		fields: [
			{
				fieldtype: 'HTML',
				fieldname: 'dashboard_html'
			}
		]
	});
	
	// Fetch dashboard data
	frappe.call({
		method: 'advanced_projects.api.get_project_dashboard',
		args: {
			project: frm.doc.name
		},
		callback: function(r) {
			if (r.message) {
				let data = r.message;
				let html = get_dashboard_html(data, frm.doc);
				d.fields_dict.dashboard_html.$wrapper.html(html);
			} else {
				// Fallback if API not implemented yet
				let html = get_basic_dashboard_html(frm.doc);
				d.fields_dict.dashboard_html.$wrapper.html(html);
			}
		},
		error: function() {
			// Fallback on error
			let html = get_basic_dashboard_html(frm.doc);
			d.fields_dict.dashboard_html.$wrapper.html(html);
		}
	});
	
	d.show();
}

function get_basic_dashboard_html(doc) {
	return `
		<div style="padding: 20px;">
			<h3 style="margin-top: 0;">${doc.project_name}</h3>
			
			<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin: 20px 0;">
				<div style="padding: 15px; background: #f8f9fa; border-radius: 8px; border-left: 4px solid #007bff;">
					<div style="font-size: 12px; color: #666;">Status</div>
					<div style="font-size: 18px; font-weight: bold; margin-top: 5px;">${doc.status || 'N/A'}</div>
				</div>
				
				<div style="padding: 15px; background: #f8f9fa; border-radius: 8px; border-left: 4px solid #28a745;">
					<div style="font-size: 12px; color: #666;">Progress</div>
					<div style="font-size: 18px; font-weight: bold; margin-top: 5px;">${doc.progress_percentage || 0}%</div>
				</div>
				
				<div style="padding: 15px; background: #f8f9fa; border-radius: 8px; border-left: 4px solid #ffc107;">
					<div style="font-size: 12px; color: #666;">Methodology</div>
					<div style="font-size: 18px; font-weight: bold; margin-top: 5px;">${doc.methodology || 'N/A'}</div>
				</div>
				
				<div style="padding: 15px; background: #f8f9fa; border-radius: 8px; border-left: 4px solid #17a2b8;">
					<div style="font-size: 12px; color: #666;">Manager</div>
					<div style="font-size: 18px; font-weight: bold; margin-top: 5px;">${doc.project_manager || 'N/A'}</div>
				</div>
			</div>
			
			<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-top: 20px;">
				<div style="padding: 15px; background: #fff; border: 1px solid #ddd; border-radius: 8px;">
					<h4 style="margin-top: 0;">Timeline</h4>
					<p><strong>Start:</strong> ${frappe.datetime.str_to_user(doc.start_date) || 'N/A'}</p>
					<p><strong>End:</strong> ${frappe.datetime.str_to_user(doc.end_date) || 'N/A'}</p>
					<p><strong>Duration:</strong> ${doc.start_date && doc.end_date ? frappe.datetime.get_diff(doc.end_date, doc.start_date) + ' days' : 'N/A'}</p>
				</div>
				
				<div style="padding: 15px; background: #fff; border: 1px solid #ddd; border-radius: 8px;">
					<h4 style="margin-top: 0;">Budget</h4>
					<p><strong>Budget:</strong> ${doc.budget ? frappe.format(doc.budget, {fieldtype: 'Currency'}) : 'N/A'}</p>
					<p><strong>Actual Cost:</strong> ${doc.actual_cost ? frappe.format(doc.actual_cost, {fieldtype: 'Currency'}) : 'N/A'}</p>
					<p><strong>Variance:</strong> ${doc.budget && doc.actual_cost ? frappe.format(doc.budget - doc.actual_cost, {fieldtype: 'Currency'}) : 'N/A'}</p>
				</div>
			</div>
			
			<div style="margin-top: 20px; padding: 15px; background: #e7f3ff; border-radius: 8px;">
				<h4 style="margin-top: 0;">Quick Actions</h4>
				<p>
					<a href="/app/ap-risk-register?project=${doc.name}">View Risks</a> | 
					<a href="/app/ap-issue-log?project=${doc.name}">View Issues</a> | 
					<a href="/app/ap-change-request?project=${doc.name}">View Change Requests</a>
				</p>
			</div>
			
			<div style="margin-top: 15px; padding: 10px; background: #fff3cd; border-radius: 8px; border-left: 4px solid #ffc107;">
				<small><strong>Note:</strong> This is a basic dashboard. Full analytics dashboard with charts and metrics coming soon!</small>
			</div>
		</div>
	`;
}

function get_dashboard_html(data, doc) {
	// If API returns data, format it nicely
	return get_basic_dashboard_html(doc) + `
		<div style="padding: 20px; margin-top: 20px; background: #f8f9fa; border-radius: 8px;">
			<h4>API Data</h4>
			<pre>${JSON.stringify(data, null, 2)}</pre>
		</div>
	`;
}
