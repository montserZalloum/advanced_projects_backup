# Copyright (c) 2025, Corex and contributors
# For license information, please see license.txt

import frappe
from frappe import _


@frappe.whitelist()
def get_dashboard_data():
	"""Get dashboard statistics and data"""
	
	# Get enabled methodologies
	settings = frappe.get_single("AP Settings")
	enabled_methodologies = []
	if settings.enabled_methodologies:
		enabled_methodologies = [m.strip() for m in settings.enabled_methodologies.split(",")]
	
	# Count projects by status
	total_projects = frappe.db.count("AP Project")
	active_projects = frappe.db.count("AP Project", {"status": "Active"})
	
	# Count at-risk projects (high risk items)
	at_risk_projects = frappe.db.sql("""
		SELECT COUNT(DISTINCT project)
		FROM `tabAP Risk Register`
		WHERE status NOT IN ('Closed', 'Mitigated')
		AND risk_score >= 15
	""")[0][0]
	
	# Count upcoming milestones (next 30 days)
	from frappe.utils import add_days, today
	upcoming_milestones = frappe.db.count("AP Milestone", {
		"status": ["in", ["Planned", "In Progress"]],
		"target_date": ["between", [today(), add_days(today(), 30)]]
	})
	
	# Get recent projects
	recent_projects = frappe.db.get_all(
		"AP Project",
		fields=["name", "project_name", "methodology_type", "status", "project_manager"],
		order_by="modified desc",
		limit=10
	)
	
	return {
		"total_projects": total_projects,
		"active_projects": active_projects,
		"at_risk_projects": at_risk_projects,
		"upcoming_milestones": upcoming_milestones,
		"enabled_methodologies": enabled_methodologies,
		"recent_projects": recent_projects
	}


@frappe.whitelist()
def get_project_health(project):
	"""Calculate project health score"""
	
	# Get risk score
	high_risks = frappe.db.count("AP Risk Register", {
		"project": project,
		"risk_score": [">=", 15],
		"status": ["!=", "Closed"]
	})
	
	# Get issue count
	open_issues = frappe.db.count("AP Issue Log", {
		"project": project,
		"status": ["in", ["Open", "In Progress"]]
	})
	
	# Get overdue milestones
	from frappe.utils import today
	overdue_milestones = frappe.db.count("AP Milestone", {
		"project": project,
		"target_date": ["<", today()],
		"status": ["!=", "Achieved"]
	})
	
	# Calculate health score (0-100)
	health_score = 100
	health_score -= (high_risks * 10)  # -10 per high risk
	health_score -= (open_issues * 2)  # -2 per open issue
	health_score -= (overdue_milestones * 15)  # -15 per overdue milestone
	health_score = max(0, health_score)
	
	# Determine health status
	if health_score >= 80:
		status = "Healthy"
		color = "green"
	elif health_score >= 60:
		status = "At Risk"
		color = "yellow"
	else:
		status = "Critical"
		color = "red"
	
	return {
		"health_score": health_score,
		"status": status,
		"color": color,
		"high_risks": high_risks,
		"open_issues": open_issues,
		"overdue_milestones": overdue_milestones
	}


@frappe.whitelist()
def get_sprint_burndown(sprint):
	"""Get burndown data for a sprint"""
	
	sprint_doc = frappe.get_doc("AP Sprint", sprint)
	
	# Get all user stories in the sprint
	stories = frappe.db.get_all(
		"AP User Story",
		filters={"sprint": sprint},
		fields=["name", "story_points", "status", "modified"]
	)
	
	# Calculate ideal burndown
	from frappe.utils import date_diff, getdate
	total_days = date_diff(sprint_doc.end_date, sprint_doc.start_date) + 1
	total_points = sum([s.story_points or 0 for s in stories])
	
	ideal_burndown = []
	for day in range(total_days + 1):
		remaining = total_points - (total_points / total_days * day)
		ideal_burndown.append({
			"day": day,
			"remaining": max(0, remaining)
		})
	
	# Calculate actual burndown (simplified - would need time-series data)
	completed_points = sum([s.story_points or 0 for s in stories if s.status == "Done"])
	remaining_points = total_points - completed_points
	
	return {
		"ideal": ideal_burndown,
		"total_points": total_points,
		"completed_points": completed_points,
		"remaining_points": remaining_points
	}


@frappe.whitelist()
def get_velocity_report(project):
	"""Get velocity report for Agile project"""
	
	sprints = frappe.db.get_all(
		"AP Sprint",
		filters={"project": project, "status": "Completed"},
		fields=["name", "sprint_name", "sprint_number", "actual_velocity", "planned_capacity"],
		order_by="sprint_number"
	)
	
	# Calculate average velocity
	velocities = [s.actual_velocity or 0 for s in sprints]
	avg_velocity = sum(velocities) / len(velocities) if velocities else 0
	
	return {
		"sprints": sprints,
		"average_velocity": avg_velocity,
		"sprint_count": len(sprints)
	}


@frappe.whitelist()
def get_risk_matrix(project):
	"""Get risk matrix data"""
	
	risks = frappe.db.get_all(
		"AP Risk Register",
		filters={"project": project, "status": ["!=", "Closed"]},
		fields=["name", "risk_id", "risk_description", "probability", "impact", "risk_score", "category"]
	)
	
	# Map probability and impact to numeric values
	prob_map = {"Very Low": 1, "Low": 2, "Medium": 3, "High": 4, "Very High": 5}
	impact_map = {"Very Low": 1, "Low": 2, "Medium": 3, "High": 4, "Very High": 5}
	
	matrix_data = []
	for risk in risks:
		matrix_data.append({
			"risk_id": risk.risk_id,
			"description": risk.risk_description,
			"probability": prob_map.get(risk.probability, 3),
			"impact": impact_map.get(risk.impact, 3),
			"score": risk.risk_score,
			"category": risk.category
		})
	
	return matrix_data


@frappe.whitelist()
def get_waste_analysis(project):
	"""Get waste analysis for Lean projects"""
	
	wastes = frappe.db.get_all(
		"AP Waste Log",
		filters={"project": project},
		fields=["waste_type", "impact", "status"]
	)
	
	# Group by waste type
	waste_summary = {}
	for waste in wastes:
		wtype = waste.waste_type
		if wtype not in waste_summary:
			waste_summary[wtype] = {"total": 0, "eliminated": 0, "in_progress": 0}
		
		waste_summary[wtype]["total"] += 1
		if waste.status == "Eliminated":
			waste_summary[wtype]["eliminated"] += 1
		elif waste.status in ["Action Planned", "In Progress"]:
			waste_summary[wtype]["in_progress"] += 1
	
	return waste_summary


@frappe.whitelist()
def calculate_earned_value(project):
	"""Calculate Earned Value Management metrics"""
	
	project_doc = frappe.get_doc("AP Project", project)
	
	# Planned Value (PV) = Budget
	pv = project_doc.planned_budget or 0
	
	# Actual Cost (AC)
	ac = project_doc.actual_cost or 0
	
	# Earned Value (EV) - would need to calculate based on completed work
	# Simplified: based on milestone completion
	total_milestones = frappe.db.count("AP Milestone", {"project": project})
	achieved_milestones = frappe.db.count("AP Milestone", {"project": project, "status": "Achieved"})
	
	ev = 0
	if total_milestones > 0:
		completion_pct = achieved_milestones / total_milestones
		ev = pv * completion_pct
	
	# Calculate variances
	cv = ev - ac  # Cost Variance
	sv = ev - pv  # Schedule Variance
	
	# Calculate performance indices
	cpi = ev / ac if ac > 0 else 0  # Cost Performance Index
	spi = ev / pv if pv > 0 else 0  # Schedule Performance Index
	
	return {
		"pv": pv,
		"ev": ev,
		"ac": ac,
		"cv": cv,
		"sv": sv,
		"cpi": cpi,
		"spi": spi,
		"completion_pct": completion_pct * 100 if total_milestones > 0 else 0
	}


@frappe.whitelist()
def get_gantt_data(project):
	"""Get Gantt chart data for Waterfall projects"""
	
	tasks = []
	
	# Get phases
	phases = frappe.db.get_all(
		"AP Phase",
		filters={"project": project},
		fields=["name", "phase_name", "start_date", "end_date", "status", "sequence"],
		order_by="sequence"
	)
	
	for phase in phases:
		tasks.append({
			"id": phase.name,
			"name": phase.phase_name,
			"start": phase.start_date,
			"end": phase.end_date,
			"progress": 50 if phase.status == "In Progress" else (100 if phase.status == "Completed" else 0),
			"type": "phase"
		})
	
	# Get milestones
	milestones = frappe.db.get_all(
		"AP Milestone",
		filters={"project": project},
		fields=["name", "milestone_name", "target_date", "status"],
		order_by="target_date"
	)
	
	for milestone in milestones:
		tasks.append({
			"id": milestone.name,
			"name": milestone.milestone_name,
			"start": milestone.target_date,
			"end": milestone.target_date,
			"progress": 100 if milestone.status == "Achieved" else 0,
			"type": "milestone"
		})
	
	return tasks


@frappe.whitelist()
def get_project_dashboard(project):
	"""Get comprehensive dashboard data for a single project"""
	
	# Get project details
	project_doc = frappe.get_doc("AP Project", project)
	
	# Get counts (with error handling)
	try:
		risk_count = frappe.db.count("AP Risk Register", {"project": project})
		high_risk_count = frappe.db.count("AP Risk Register", {
			"project": project,
			"risk_score": [">=", 15],
			"status": ["!=", "Closed"]
		})
	except:
		risk_count = 0
		high_risk_count = 0
	
	try:
		issue_count = frappe.db.count("AP Issue Log", {"project": project})
		open_issue_count = frappe.db.count("AP Issue Log", {
			"project": project,
			"status": ["in", ["Open", "In Progress"]]
		})
	except:
		issue_count = 0
		open_issue_count = 0
	
	try:
		change_request_count = frappe.db.count("AP Change Request", {"project": project})
		pending_cr_count = frappe.db.count("AP Change Request", {
			"project": project,
			"status": "Pending"
		})
	except:
		change_request_count = 0
		pending_cr_count = 0
	
	# Get team count (safely handle if table doesn't exist)
	try:
		team_count = len(project_doc.project_team) if hasattr(project_doc, 'project_team') else 0
	except:
		team_count = 0
	
	# Methodology-specific counts
	methodology_data = {}
	
	try:
		if project_doc.methodology_type == "Agile":
			sprint_count = frappe.db.count("AP Sprint", {"project": project})
			active_sprints = frappe.db.count("AP Sprint", {
				"project": project,
				"status": "Active"
			})
			user_story_count = frappe.db.count("AP User Story", {"project": project})
			
			methodology_data = {
				"sprints": sprint_count,
				"active_sprints": active_sprints,
				"user_stories": user_story_count
			}
		
		elif project_doc.methodology_type == "Waterfall":
			phase_count = frappe.db.count("AP Phase", {"project": project})
			milestone_count = frappe.db.count("AP Milestone", {"project": project})
			
			methodology_data = {
				"phases": phase_count,
				"milestones": milestone_count
			}
		
		elif project_doc.methodology_type == "Lean":
			kanban_count = frappe.db.count("AP Kanban Card", {"project": project})
			waste_count = frappe.db.count("AP Waste Log", {"project": project})
			
			methodology_data = {
				"kanban_cards": kanban_count,
				"waste_logs": waste_count
			}
	except Exception as e:
		frappe.log_error(f"Error fetching methodology data: {str(e)}")
		methodology_data = {}
	
	# Calculate budget variance
	budget_variance = None
	budget_variance_percent = None
	if project_doc.planned_budget and project_doc.actual_cost:
		budget_variance = project_doc.planned_budget - project_doc.actual_cost
		budget_variance_percent = (budget_variance / project_doc.planned_budget) * 100
	
	# Get project health (with error handling)
	try:
		health = get_project_health(project)
	except:
		health = {
			"health_score": 100,
			"status": "Unknown",
			"color": "gray",
			"high_risks": 0,
			"open_issues": 0,
			"overdue_milestones": 0
		}
	
	return {
		"project": {
			"name": project_doc.name,
			"project_name": project_doc.project_name,
			"status": project_doc.status,
			"methodology": project_doc.methodology_type,
			"start_date": project_doc.start_date,
			"end_date": project_doc.end_date,
			"budget": project_doc.planned_budget,
			"actual_cost": project_doc.actual_cost,
			"budget_variance": budget_variance,
			"budget_variance_percent": budget_variance_percent,
			"project_manager": project_doc.project_manager
		},
		"counts": {
			"team_members": team_count,
			"total_risks": risk_count,
			"high_risks": high_risk_count,
			"total_issues": issue_count,
			"open_issues": open_issue_count,
			"total_change_requests": change_request_count,
			"pending_change_requests": pending_cr_count
		},
		"methodology_data": methodology_data,
		"health": health
	}
