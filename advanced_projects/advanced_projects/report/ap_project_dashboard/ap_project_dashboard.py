# Copyright (c) 2025, Corex and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	chart = get_chart_data(data)
	summary = get_summary(data)
	
	return columns, data, None, chart, summary


def get_columns():
	"""Define report columns"""
	return [
		{
			"fieldname": "project_name",
			"label": _("Project Name"),
			"fieldtype": "Link",
			"options": "AP Project",
			"width": 200
		},
		{
			"fieldname": "status",
			"label": _("Status"),
			"fieldtype": "Data",
			"width": 100
		},
		{
			"fieldname": "methodology",
			"label": _("Methodology"),
			"fieldtype": "Data",
			"width": 100
		},
		{
			"fieldname": "health_score",
			"label": _("Health Score"),
			"fieldtype": "Data",
			"width": 100
		},
		{
			"fieldname": "project_manager",
			"label": _("Manager"),
			"fieldtype": "Link",
			"options": "User",
			"width": 150
		},
		{
			"fieldname": "budget",
			"label": _("Budget"),
			"fieldtype": "Currency",
			"width": 120
		},
		{
			"fieldname": "actual_cost",
			"label": _("Actual Cost"),
			"fieldtype": "Currency",
			"width": 120
		},
		{
			"fieldname": "variance",
			"label": _("Variance"),
			"fieldtype": "Currency",
			"width": 120
		},
		{
			"fieldname": "start_date",
			"label": _("Start Date"),
			"fieldtype": "Date",
			"width": 100
		},
		{
			"fieldname": "end_date",
			"label": _("End Date"),
			"fieldtype": "Date",
			"width": 100
		},
		{
			"fieldname": "risks",
			"label": _("High Risks"),
			"fieldtype": "Int",
			"width": 80
		},
		{
			"fieldname": "issues",
			"label": _("Open Issues"),
			"fieldtype": "Int",
			"width": 80
		}
	]


def get_data(filters):
	"""Get project data"""
	
	# Build conditions
	conditions = []
	if filters.get("status"):
		conditions.append(f"p.status = '{filters.get('status')}'")
	if filters.get("methodology"):
		conditions.append(f"p.methodology_type = '{filters.get('methodology')}'")
	if filters.get("project_manager"):
		conditions.append(f"p.project_manager = '{filters.get('project_manager')}'")
	
	where_clause = " AND " + " AND ".join(conditions) if conditions else ""
	
	# Get projects
	projects = frappe.db.sql(f"""
		SELECT 
			p.name,
			p.project_name,
			p.status,
			p.methodology_type as methodology,
			p.project_manager,
			p.planned_budget as budget,
			p.actual_cost,
			p.start_date,
			p.end_date
		FROM `tabAP Project` p
		WHERE p.docstatus < 2
		{where_clause}
		ORDER BY p.modified DESC
	""", as_dict=1)
	
	# Enhance with additional data
	for project in projects:
		# Calculate variance
		if project.budget and project.actual_cost:
			project['variance'] = project.budget - project.actual_cost
		else:
			project['variance'] = None
		
		# Get risk count (with error handling for missing table)
		try:
			project['risks'] = frappe.db.count("AP Risk Register", {
				"project": project.name,
				"risk_score": [">=", 15],
				"status": ["!=", "Closed"]
			})
		except Exception as e:
			frappe.log_error(f"Error fetching risks for {project.name}: {str(e)}")
			project['risks'] = 0
		
		# Get issue count (with error handling for missing table)
		try:
			project['issues'] = frappe.db.count("AP Issue Log", {
				"project": project.name,
				"status": ["in", ["Open", "In Progress"]]
			})
		except Exception as e:
			frappe.log_error(f"Error fetching issues for {project.name}: {str(e)}")
			project['issues'] = 0
		
		# Calculate health score
		health_score = 100
		health_score -= (project['risks'] * 10)
		health_score -= (project['issues'] * 2)
		health_score = max(0, health_score)
		
		if health_score >= 80:
			project['health_score'] = f"🟢 {health_score}"
		elif health_score >= 60:
			project['health_score'] = f"🟡 {health_score}"
		else:
			project['health_score'] = f"🔴 {health_score}"
	
	return projects


def get_chart_data(data):
	"""Generate chart for dashboard"""
	
	# Status distribution
	status_count = {}
	for project in data:
		status = project.get('status', 'Unknown')
		status_count[status] = status_count.get(status, 0) + 1
	
	# Methodology distribution
	methodology_count = {}
	for project in data:
		methodology = project.get('methodology', 'Unknown')
		methodology_count[methodology] = methodology_count.get(methodology, 0) + 1
	
	return {
		"data": {
			"labels": list(status_count.keys()),
			"datasets": [
				{
					"name": "Projects by Status",
					"values": list(status_count.values())
				}
			]
		},
		"type": "donut",
		"colors": ["#28a745", "#ffc107", "#17a2b8", "#dc3545", "#6c757d"]
	}


def get_summary(data):
	"""Generate summary cards"""
	
	total_projects = len(data)
	active_projects = len([p for p in data if p.get('status') == 'In Progress'])
	at_risk = len([p for p in data if p.get('risks', 0) > 0])
	
	total_budget = sum([p.get('budget', 0) or 0 for p in data])
	total_actual = sum([p.get('actual_cost', 0) or 0 for p in data])
	
	return [
		{
			"value": total_projects,
			"label": _("Total Projects"),
			"datatype": "Int",
			"indicator": "blue"
		},
		{
			"value": active_projects,
			"label": _("Active Projects"),
			"datatype": "Int",
			"indicator": "green"
		},
		{
			"value": at_risk,
			"label": _("At Risk Projects"),
			"datatype": "Int",
			"indicator": "red" if at_risk > 0 else "green"
		},
		{
			"value": total_budget,
			"label": _("Total Budget"),
			"datatype": "Currency",
			"indicator": "blue"
		},
		{
			"value": total_actual,
			"label": _("Total Actual Cost"),
			"datatype": "Currency",
			"indicator": "orange"
		}
	]
