// Advanced Projects - Main JavaScript

frappe.provide('advanced_projects');

// Initialize when frappe is ready (for desk)
$(document).ready(function() {
	if (frappe.boot) {
		advanced_projects.init();
	}
});

advanced_projects = {
	init: function() {
		// Add module-specific initialization
		this.setup_methodology_helpers();
		this.setup_quick_actions();
	},
	
	setup_methodology_helpers: function() {
		// Helper functions for different methodologies
		this.agile = {
			calculate_velocity: function(sprint) {
				frappe.call({
					method: 'advanced_projects.api.get_velocity_report',
					args: { project: sprint },
					callback: function(r) {
						if (r.message) {
							return r.message.average_velocity;
						}
					}
				});
			},
			
			show_burndown: function(sprint) {
				frappe.call({
					method: 'advanced_projects.api.get_sprint_burndown',
					args: { sprint: sprint },
					callback: function(r) {
						if (r.message) {
							advanced_projects.charts.render_burndown(r.message);
						}
					}
				});
			}
		};
		
		this.waterfall = {
			show_gantt: function(project) {
				frappe.call({
					method: 'advanced_projects.api.get_gantt_data',
					args: { project: project },
					callback: function(r) {
						if (r.message) {
							advanced_projects.charts.render_gantt(r.message);
						}
					}
				});
			}
		};
		
		this.lean = {
			show_waste_analysis: function(project) {
				frappe.call({
					method: 'advanced_projects.api.get_waste_analysis',
					args: { project: project },
					callback: function(r) {
						if (r.message) {
							advanced_projects.charts.render_waste_chart(r.message);
						}
					}
				});
			}
		};
	},
	
	setup_quick_actions: function() {
		// Add quick action buttons to various forms
		$(document).on('app-ready', function() {
			// Add custom buttons based on doctype
			frappe.ui.form.on('AP Project', {
				refresh: function(frm) {
					advanced_projects.add_project_actions(frm);
				}
			});
			
			frappe.ui.form.on('AP Sprint', {
				refresh: function(frm) {
					advanced_projects.add_sprint_actions(frm);
				}
			});
		});
	},
	
	add_project_actions: function(frm) {
		if (!frm.doc.__islocal) {
			// Add health check button
			frm.add_custom_button(__('View Health'), function() {
				advanced_projects.show_project_health(frm.doc.name);
			}, __('Reports'));
			
			// Add methodology-specific buttons
			if (frm.doc.methodology_type === 'Agile' || frm.doc.methodology_type === 'Hybrid') {
				frm.add_custom_button(__('Create Sprint'), function() {
					frappe.new_doc('AP Sprint', {
						project: frm.doc.name
					});
				}, __('Create'));
				
				frm.add_custom_button(__('Velocity Chart'), function() {
					advanced_projects.agile.show_velocity(frm.doc.name);
				}, __('Reports'));
			}
			
			if (frm.doc.methodology_type === 'Waterfall' || frm.doc.methodology_type === 'Hybrid') {
				frm.add_custom_button(__('Gantt Chart'), function() {
					advanced_projects.waterfall.show_gantt(frm.doc.name);
				}, __('Reports'));
				
				frm.add_custom_button(__('Create Phase'), function() {
					frappe.new_doc('AP Phase', {
						project: frm.doc.name
					});
				}, __('Create'));
			}
			
			if (frm.doc.methodology_type === 'Lean') {
				frm.add_custom_button(__('Waste Analysis'), function() {
					advanced_projects.lean.show_waste_analysis(frm.doc.name);
				}, __('Reports'));
			}
			
			// Common actions
			frm.add_custom_button(__('Log Risk'), function() {
				frappe.new_doc('AP Risk Register', {
					project: frm.doc.name
				});
			}, __('Create'));
			
			frm.add_custom_button(__('Log Issue'), function() {
				frappe.new_doc('AP Issue Log', {
					project: frm.doc.name
				});
			}, __('Create'));
		}
	},
	
	add_sprint_actions: function(frm) {
		if (!frm.doc.__islocal && frm.doc.status !== 'Completed') {
			frm.add_custom_button(__('Burndown Chart'), function() {
				advanced_projects.agile.show_burndown(frm.doc.name);
			});
			
			frm.add_custom_button(__('Complete Sprint'), function() {
				frappe.confirm(
					__('Are you sure you want to complete this sprint?'),
					function() {
						frm.set_value('status', 'Completed');
						frm.save();
					}
				);
			});
		}
	},
	
	show_project_health: function(project) {
		frappe.call({
			method: 'advanced_projects.api.get_project_health',
			args: { project: project },
			callback: function(r) {
				if (r.message) {
					let health = r.message;
					let indicator = health.color === 'green' ? 'green' : 
									(health.color === 'yellow' ? 'orange' : 'red');
					
					frappe.msgprint({
						title: __('Project Health Report'),
						indicator: indicator,
						message: `
							<div class="ap-health-report">
								<h4>Health Score: ${health.health_score}/100</h4>
								<p><strong>Status:</strong> ${health.status}</p>
								<hr>
								<ul>
									<li>High Risks: ${health.high_risks}</li>
									<li>Open Issues: ${health.open_issues}</li>
									<li>Overdue Milestones: ${health.overdue_milestones}</li>
								</ul>
							</div>
						`
					});
				}
			}
		});
	},
	
	charts: {
		render_burndown: function(data) {
			// Create dialog with burndown chart
			let d = new frappe.ui.Dialog({
				title: __('Sprint Burndown Chart'),
				size: 'large',
				fields: [
					{
						fieldtype: 'HTML',
						fieldname: 'chart_html'
					}
				]
			});
			
			d.show();
			
			// Render chart using Frappe Charts
			let chart_data = {
				labels: data.ideal.map(d => `Day ${d.day}`),
				datasets: [
					{
						name: 'Ideal',
						values: data.ideal.map(d => d.remaining)
					},
					{
						name: 'Actual',
						values: [data.total_points, data.remaining_points]
					}
				]
			};
			
			new frappe.Chart(d.fields_dict.chart_html.wrapper, {
				title: "Sprint Burndown",
				data: chart_data,
				type: 'line',
				height: 400,
				colors: ['#28a745', '#007bff']
			});
		},
		
		render_gantt: function(tasks) {
			// Create dialog with Gantt chart
			let d = new frappe.ui.Dialog({
				title: __('Project Gantt Chart'),
				size: 'extra-large',
				fields: [
					{
						fieldtype: 'HTML',
						fieldname: 'gantt_html'
					}
				]
			});
			
			d.show();
			
			// Render Gantt using Frappe Gantt
			if (window.Gantt) {
				new Gantt(d.fields_dict.gantt_html.wrapper, tasks, {
					view_mode: 'Month',
					bar_height: 30,
					bar_corner_radius: 3,
					arrow_curve: 5,
					padding: 18,
					date_format: 'YYYY-MM-DD'
				});
			}
		},
		
		render_waste_chart: function(data) {
			// Create dialog with waste analysis chart
			let d = new frappe.ui.Dialog({
				title: __('Waste Analysis'),
				size: 'large',
				fields: [
					{
						fieldtype: 'HTML',
						fieldname: 'chart_html'
					}
				]
			});
			
			d.show();
			
			// Prepare data
			let labels = Object.keys(data);
			let totals = labels.map(k => data[k].total);
			let eliminated = labels.map(k => data[k].eliminated);
			
			new frappe.Chart(d.fields_dict.chart_html.wrapper, {
				title: "Waste by Type",
				data: {
					labels: labels,
					datasets: [
						{
							name: 'Total',
							values: totals
						},
						{
							name: 'Eliminated',
							values: eliminated
						}
					]
				},
				type: 'bar',
				height: 400,
				colors: ['#dc3545', '#28a745']
			});
		}
	},
	
	// Utility functions
	utils: {
		format_duration: function(hours) {
			if (hours < 8) {
				return `${hours}h`;
			}
			let days = Math.floor(hours / 8);
			let remaining_hours = hours % 8;
			return `${days}d ${remaining_hours}h`;
		},
		
		get_status_color: function(status) {
			const colors = {
				'Planning': 'blue',
				'Active': 'green',
				'On Hold': 'orange',
				'Completed': 'darkgreen',
				'Cancelled': 'red',
				'To Do': 'gray',
				'In Progress': 'blue',
				'Done': 'green',
				'Blocked': 'red'
			};
			return colors[status] || 'gray';
		}
	}
};

// Export for use in other scripts
window.advanced_projects = advanced_projects;
