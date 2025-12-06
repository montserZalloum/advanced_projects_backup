#!/usr/bin/env python3
"""
Script to generate all Advanced Projects doctypes
Run from bench directory: python apps/advanced_projects/generate_doctypes.py
"""

import os
import json
from pathlib import Path

# Base path for doctypes
BASE_PATH = Path("apps/advanced_projects/advanced_projects/advanced_projects/doctype")

# Common template for Python controller
PY_TEMPLATE = """# Copyright (c) 2025, Corex and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class {class_name}(Document):
	{docstring}
	pass
"""

# Common template for JS controller
JS_TEMPLATE = """// Copyright (c) 2025, Corex and contributors
// For license information, please see license.txt

frappe.ui.form.on('{doctype_name}', {{
	refresh: function(frm) {{
		// Custom logic here
	}}
}});
"""

# Common template for test file
TEST_TEMPLATE = """# -*- coding: utf-8 -*-
# Copyright (c) 2025, Corex and Contributors
# See license.txt

import frappe
import unittest


class Test{class_name}(unittest.TestCase):
	def test_{method_name}(self):
		pass
"""

INIT_TEMPLATE = """# Initialization file
"""

# Define all doctypes with their fields
DOCTYPES = {
	"AP Project": {
		"fields": [
			{"fieldname": "project_name", "fieldtype": "Data", "label": "Project Name", "reqd": 1, "in_list_view": 1},
			{"fieldname": "project_code", "fieldtype": "Data", "label": "Project Code", "unique": 1},
			{"fieldname": "column_break_3", "fieldtype": "Column Break"},
			{"fieldname": "methodology_type", "fieldtype": "Select", "label": "Methodology", "options": "Agile\\nWaterfall\\nLean\\nHybrid", "reqd": 1, "in_list_view": 1},
			{"fieldname": "project_phase", "fieldtype": "Select", "label": "Project Phase", "options": "Initiating\\nPlanning\\nExecuting\\nMonitoring & Controlling\\nClosing", "reqd": 1},
			{"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Planning\\nActive\\nOn Hold\\nCompleted\\nCancelled", "default": "Planning", "in_list_view": 1},
			
			{"fieldname": "section_break_7", "fieldtype": "Section Break", "label": "Key Personnel"},
			{"fieldname": "sponsor", "fieldtype": "Link", "label": "Sponsor", "options": "User"},
			{"fieldname": "project_manager", "fieldtype": "Link", "label": "Project Manager", "options": "User", "reqd": 1},
			{"fieldname": "column_break_10", "fieldtype": "Column Break"},
			{"fieldname": "company", "fieldtype": "Link", "label": "Company", "options": "Company"},
			
			{"fieldname": "section_break_12", "fieldtype": "Section Break", "label": "Dates & Budget"},
			{"fieldname": "start_date", "fieldtype": "Date", "label": "Start Date", "reqd": 1},
			{"fieldname": "end_date", "fieldtype": "Date", "label": "End Date", "reqd": 1},
			{"fieldname": "column_break_15", "fieldtype": "Column Break"},
			{"fieldname": "planned_budget", "fieldtype": "Currency", "label": "Planned Budget"},
			{"fieldname": "actual_cost", "fieldtype": "Currency", "label": "Actual Cost", "read_only": 1},
			
			{"fieldname": "section_break_18", "fieldtype": "Section Break", "label": "Project Details"},
			{"fieldname": "description", "fieldtype": "Text Editor", "label": "Description"},
			{"fieldname": "objectives", "fieldtype": "Text", "label": "Objectives"},
			
			{"fieldname": "section_break_21", "fieldtype": "Section Break", "label": "Constraints & Assumptions"},
			{"fieldname": "constraints", "fieldtype": "Table", "label": "Constraints", "options": "AP Project Constraint"},
			{"fieldname": "assumptions", "fieldtype": "Table", "label": "Assumptions", "options": "AP Project Assumption"},
			
			{"fieldname": "section_break_24", "fieldtype": "Section Break", "label": "Success Criteria"},
			{"fieldname": "success_criteria", "fieldtype": "Table", "label": "Success Criteria", "options": "AP Project Success Criteria"},
			
			{"fieldname": "section_break_26", "fieldtype": "Section Break", "label": "Baselines"},
			{"fieldname": "scope_baseline", "fieldtype": "Long Text", "label": "Scope Baseline"},
			{"fieldname": "schedule_baseline", "fieldtype": "Long Text", "label": "Schedule Baseline"},
			{"fieldname": "cost_baseline", "fieldtype": "Long Text", "label": "Cost Baseline"},
			
			{"fieldname": "section_break_30", "fieldtype": "Section Break", "label": "Stakeholders"},
			{"fieldname": "stakeholders", "fieldtype": "Table", "label": "Stakeholders", "options": "AP Project Stakeholder Item"},
		],
		"autoname": "field:project_name",
		"title_field": "project_name",
		"track_changes": 1,
		"is_tree": 0,
	},
	
	"AP Project Constraint": {
		"fields": [
			{"fieldname": "constraint_description", "fieldtype": "Text", "label": "Constraint Description", "in_list_view": 1, "reqd": 1},
			{"fieldname": "impact", "fieldtype": "Select", "label": "Impact", "options": "Low\\nMedium\\nHigh", "in_list_view": 1},
		],
		"istable": 1,
	},
	
	"AP Project Assumption": {
		"fields": [
			{"fieldname": "assumption_description", "fieldtype": "Text", "label": "Assumption Description", "in_list_view": 1, "reqd": 1},
			{"fieldname": "validation_status", "fieldtype": "Select", "label": "Validation Status", "options": "Not Validated\\nValidated\\nInvalid", "in_list_view": 1},
		],
		"istable": 1,
	},
	
	"AP Project Success Criteria": {
		"fields": [
			{"fieldname": "criteria", "fieldtype": "Data", "label": "Criteria", "in_list_view": 1, "reqd": 1},
			{"fieldname": "target_value", "fieldtype": "Data", "label": "Target Value", "in_list_view": 1},
			{"fieldname": "achieved", "fieldtype": "Check", "label": "Achieved", "in_list_view": 1},
		],
		"istable": 1,
	},
	
	"AP Project Stakeholder Item": {
		"fields": [
			{"fieldname": "stakeholder", "fieldtype": "Link", "label": "Stakeholder", "options": "AP Stakeholder", "in_list_view": 1, "reqd": 1},
			{"fieldname": "role", "fieldtype": "Data", "label": "Role", "in_list_view": 1},
		],
		"istable": 1,
	},
	
	"AP WBS Element": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "wbs_code", "fieldtype": "Data", "label": "WBS Code", "reqd": 1, "in_list_view": 1},
			{"fieldname": "parent_wbs_element", "fieldtype": "Link", "label": "Parent WBS Element", "options": "AP WBS Element"},
			{"fieldname": "column_break_4", "fieldtype": "Column Break"},
			{"fieldname": "title", "fieldtype": "Data", "label": "Title", "reqd": 1, "in_list_view": 1},
			{"fieldname": "is_group", "fieldtype": "Check", "label": "Is Group"},
			{"fieldname": "level", "fieldtype": "Int", "label": "Level", "read_only": 1},
			
			{"fieldname": "section_break_8", "fieldtype": "Section Break", "label": "Description"},
			{"fieldname": "description", "fieldtype": "Text Editor", "label": "Description"},
			{"fieldname": "deliverables", "fieldtype": "Text", "label": "Deliverables"},
			{"fieldname": "acceptance_criteria", "fieldtype": "Text", "label": "Acceptance Criteria"},
		],
		"autoname": "field:wbs_code",
		"is_tree": 1,
		"nsm_parent_field": "parent_wbs_element",
	},
	
	"AP Risk Register": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "risk_id", "fieldtype": "Data", "label": "Risk ID", "reqd": 1, "in_list_view": 1},
			{"fieldname": "column_break_3", "fieldtype": "Column Break"},
			{"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Identified\\nAssessed\\nMitigated\\nClosed", "default": "Identified", "in_list_view": 1},
			
			{"fieldname": "section_break_5", "fieldtype": "Section Break", "label": "Risk Details"},
			{"fieldname": "risk_description", "fieldtype": "Text", "label": "Risk Description", "reqd": 1},
			{"fieldname": "category", "fieldtype": "Select", "label": "Category", "options": "Technical\\nExternal\\nOrganizational\\nProject Management"},
			
			{"fieldname": "section_break_8", "fieldtype": "Section Break", "label": "Assessment"},
			{"fieldname": "probability", "fieldtype": "Select", "label": "Probability", "options": "Very Low\\nLow\\nMedium\\nHigh\\nVery High", "reqd": 1},
			{"fieldname": "impact", "fieldtype": "Select", "label": "Impact", "options": "Very Low\\nLow\\nMedium\\nHigh\\nVery High", "reqd": 1},
			{"fieldname": "column_break_11", "fieldtype": "Column Break"},
			{"fieldname": "risk_score", "fieldtype": "Int", "label": "Risk Score", "read_only": 1},
			
			{"fieldname": "section_break_13", "fieldtype": "Section Break", "label": "Mitigation"},
			{"fieldname": "mitigation_strategy", "fieldtype": "Text", "label": "Mitigation Strategy"},
			{"fieldname": "owner", "fieldtype": "Link", "label": "Owner", "options": "User"},
		],
		"autoname": "field:risk_id",
		"track_changes": 1,
	},
	
	"AP Issue Log": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "issue_id", "fieldtype": "Data", "label": "Issue ID", "reqd": 1, "in_list_view": 1},
			{"fieldname": "title", "fieldtype": "Data", "label": "Title", "reqd": 1, "in_list_view": 1},
			{"fieldname": "column_break_4", "fieldtype": "Column Break"},
			{"fieldname": "priority", "fieldtype": "Select", "label": "Priority", "options": "Low\\nMedium\\nHigh\\nCritical", "default": "Medium", "in_list_view": 1},
			{"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Open\\nIn Progress\\nResolved\\nClosed", "default": "Open", "in_list_view": 1},
			
			{"fieldname": "section_break_7", "fieldtype": "Section Break", "label": "Details"},
			{"fieldname": "description", "fieldtype": "Text Editor", "label": "Description"},
			
			{"fieldname": "section_break_9", "fieldtype": "Section Break", "label": "Assignment"},
			{"fieldname": "raised_by", "fieldtype": "Link", "label": "Raised By", "options": "User"},
			{"fieldname": "assigned_to", "fieldtype": "Link", "label": "Assigned To", "options": "User"},
			{"fieldname": "column_break_12", "fieldtype": "Column Break"},
			{"fieldname": "date_raised", "fieldtype": "Date", "label": "Date Raised", "default": "Today"},
			{"fieldname": "target_resolution_date", "fieldtype": "Date", "label": "Target Resolution Date"},
			
			{"fieldname": "section_break_15", "fieldtype": "Section Break", "label": "Resolution"},
			{"fieldname": "resolution_notes", "fieldtype": "Text", "label": "Resolution Notes"},
		],
		"autoname": "field:issue_id",
		"track_changes": 1,
	},
	
	"AP Change Request": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "change_id", "fieldtype": "Data", "label": "Change ID", "reqd": 1, "in_list_view": 1},
			{"fieldname": "title", "fieldtype": "Data", "label": "Title", "reqd": 1, "in_list_view": 1},
			{"fieldname": "column_break_4", "fieldtype": "Column Break"},
			{"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Draft\\nSubmitted\\nUnder Review\\nApproved\\nRejected\\nImplemented", "default": "Draft", "in_list_view": 1},
			
			{"fieldname": "section_break_6", "fieldtype": "Section Break", "label": "Change Details"},
			{"fieldname": "description", "fieldtype": "Text Editor", "label": "Description", "reqd": 1},
			{"fieldname": "change_type", "fieldtype": "Select", "label": "Change Type", "options": "Scope\\nSchedule\\nCost\\nQuality\\nOther"},
			
			{"fieldname": "section_break_9", "fieldtype": "Section Break", "label": "Justification"},
			{"fieldname": "justification", "fieldtype": "Text", "label": "Justification"},
			{"fieldname": "impact_analysis", "fieldtype": "Text", "label": "Impact Analysis"},
			
			{"fieldname": "section_break_12", "fieldtype": "Section Break", "label": "Request Info"},
			{"fieldname": "requested_by", "fieldtype": "Link", "label": "Requested By", "options": "User"},
			{"fieldname": "request_date", "fieldtype": "Date", "label": "Request Date", "default": "Today"},
		],
		"autoname": "field:change_id",
		"track_changes": 1,
	},
	
	"AP Stakeholder": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "stakeholder_name", "fieldtype": "Link", "label": "Stakeholder Name", "options": "User", "reqd": 1, "in_list_view": 1},
			{"fieldname": "role", "fieldtype": "Data", "label": "Role", "in_list_view": 1},
			
			{"fieldname": "section_break_4", "fieldtype": "Section Break", "label": "Analysis"},
			{"fieldname": "interest_level", "fieldtype": "Select", "label": "Interest Level", "options": "Low\\nMedium\\nHigh"},
			{"fieldname": "influence_level", "fieldtype": "Select", "label": "Influence Level", "options": "Low\\nMedium\\nHigh"},
			{"fieldname": "column_break_7", "fieldtype": "Column Break"},
			{"fieldname": "contact_frequency", "fieldtype": "Select", "label": "Contact Frequency", "options": "Daily\\nWeekly\\nBi-weekly\\nMonthly"},
			
			{"fieldname": "section_break_9", "fieldtype": "Section Break", "label": "Strategy"},
			{"fieldname": "engagement_strategy", "fieldtype": "Text", "label": "Engagement Strategy"},
		],
		"autoname": "format:{project}-{stakeholder_name}",
	},
	
	"AP Communication Plan": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "communication_type", "fieldtype": "Select", "label": "Communication Type", "options": "Status Report\\nMeeting\\nEmail Update\\nDashboard", "reqd": 1, "in_list_view": 1},
			{"fieldname": "column_break_3", "fieldtype": "Column Break"},
			{"fieldname": "frequency", "fieldtype": "Select", "label": "Frequency", "options": "Daily\\nWeekly\\nBi-weekly\\nMonthly\\nQuarterly", "in_list_view": 1},
			
			{"fieldname": "section_break_5", "fieldtype": "Section Break", "label": "Details"},
			{"fieldname": "delivery_method", "fieldtype": "Select", "label": "Delivery Method", "options": "Email\\nMeeting\\nReport\\nDashboard"},
			{"fieldname": "responsible_person", "fieldtype": "Link", "label": "Responsible Person", "options": "User"},
			
			{"fieldname": "section_break_8", "fieldtype": "Section Break", "label": "Audience"},
			{"fieldname": "audience", "fieldtype": "Table", "label": "Audience", "options": "AP Communication Audience"},
		],
		"autoname": "format:{project}-{communication_type}-{#####}",
	},
	
	"AP Communication Audience": {
		"fields": [
			{"fieldname": "stakeholder", "fieldtype": "Link", "label": "Stakeholder", "options": "User", "in_list_view": 1, "reqd": 1},
		],
		"istable": 1,
	},
	
	"AP Quality Plan": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "quality_objective", "fieldtype": "Data", "label": "Quality Objective", "reqd": 1, "in_list_view": 1},
			{"fieldname": "column_break_3", "fieldtype": "Column Break"},
			{"fieldname": "responsible_person", "fieldtype": "Link", "label": "Responsible Person", "options": "User"},
			
			{"fieldname": "section_break_5", "fieldtype": "Section Break", "label": "Standards & Metrics"},
			{"fieldname": "quality_standards", "fieldtype": "Text", "label": "Quality Standards"},
			{"fieldname": "quality_metrics", "fieldtype": "Table", "label": "Quality Metrics", "options": "AP Quality Metric"},
			
			{"fieldname": "section_break_8", "fieldtype": "Section Break", "label": "Review"},
			{"fieldname": "review_frequency", "fieldtype": "Select", "label": "Review Frequency", "options": "Weekly\\nBi-weekly\\nMonthly\\nQuarterly"},
		],
		"autoname": "format:{project}-QP-{#####}",
	},
	
	"AP Quality Metric": {
		"fields": [
			{"fieldname": "metric_name", "fieldtype": "Data", "label": "Metric Name", "in_list_view": 1, "reqd": 1},
			{"fieldname": "target_value", "fieldtype": "Data", "label": "Target Value", "in_list_view": 1},
			{"fieldname": "measurement_method", "fieldtype": "Data", "label": "Measurement Method", "in_list_view": 1},
		],
		"istable": 1,
	},
	
	"AP Resource Plan": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "plan_name", "fieldtype": "Data", "label": "Plan Name", "reqd": 1, "in_list_view": 1},
			
			{"fieldname": "section_break_3", "fieldtype": "Section Break", "label": "Resources"},
			{"fieldname": "resources", "fieldtype": "Table", "label": "Resources", "options": "AP Resource Item"},
		],
		"autoname": "field:plan_name",
	},
	
	"AP Resource Item": {
		"fields": [
			{"fieldname": "resource_type", "fieldtype": "Select", "label": "Resource Type", "options": "Human\\nEquipment\\nMaterial", "in_list_view": 1, "reqd": 1},
			{"fieldname": "resource_name", "fieldtype": "Dynamic Link", "label": "Resource Name", "options": "resource_type", "in_list_view": 1},
			{"fieldname": "allocated_hours", "fieldtype": "Float", "label": "Allocated Hours", "in_list_view": 1},
			{"fieldname": "cost_rate", "fieldtype": "Currency", "label": "Cost Rate", "in_list_view": 1},
			{"fieldname": "allocation_start", "fieldtype": "Date", "label": "Allocation Start"},
			{"fieldname": "allocation_end", "fieldtype": "Date", "label": "Allocation End"},
		],
		"istable": 1,
	},
}

# Agile Doctypes
AGILE_DOCTYPES = {
	"AP Backlog": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "backlog_name", "fieldtype": "Data", "label": "Backlog Name", "reqd": 1, "in_list_view": 1},
			{"fieldname": "column_break_3", "fieldtype": "Column Break"},
			{"fieldname": "backlog_type", "fieldtype": "Select", "label": "Backlog Type", "options": "Product Backlog\\nSprint Backlog", "default": "Product Backlog", "in_list_view": 1},
			{"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Active\\nArchived", "default": "Active"},
			
			{"fieldname": "section_break_6", "fieldtype": "Section Break", "label": "Description"},
			{"fieldname": "description", "fieldtype": "Text", "label": "Description"},
		],
		"autoname": "field:backlog_name",
	},
	
	"AP Sprint": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "sprint_name", "fieldtype": "Data", "label": "Sprint Name", "reqd": 1, "in_list_view": 1},
			{"fieldname": "sprint_number", "fieldtype": "Int", "label": "Sprint Number", "reqd": 1},
			{"fieldname": "column_break_4", "fieldtype": "Column Break"},
			{"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Planning\\nActive\\nCompleted\\nCancelled", "default": "Planning", "in_list_view": 1},
			
			{"fieldname": "section_break_6", "fieldtype": "Section Break", "label": "Dates"},
			{"fieldname": "start_date", "fieldtype": "Date", "label": "Start Date", "reqd": 1},
			{"fieldname": "end_date", "fieldtype": "Date", "label": "End Date", "reqd": 1},
			
			{"fieldname": "section_break_9", "fieldtype": "Section Break", "label": "Sprint Goal"},
			{"fieldname": "sprint_goal", "fieldtype": "Text", "label": "Sprint Goal"},
			
			{"fieldname": "section_break_11", "fieldtype": "Section Break", "label": "Capacity & Velocity"},
			{"fieldname": "planned_capacity", "fieldtype": "Int", "label": "Planned Capacity (Story Points)"},
			{"fieldname": "actual_velocity", "fieldtype": "Int", "label": "Actual Velocity", "read_only": 1},
			
			{"fieldname": "section_break_14", "fieldtype": "Section Break", "label": "Retrospective"},
			{"fieldname": "retrospective_notes", "fieldtype": "Text", "label": "Retrospective Notes"},
		],
		"autoname": "field:sprint_name",
		"track_changes": 1,
	},
	
	"AP User Story": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "story_id", "fieldtype": "Data", "label": "Story ID", "reqd": 1, "in_list_view": 1},
			{"fieldname": "title", "fieldtype": "Data", "label": "Title", "reqd": 1, "in_list_view": 1},
			{"fieldname": "column_break_4", "fieldtype": "Column Break"},
			{"fieldname": "backlog", "fieldtype": "Link", "label": "Backlog", "options": "AP Backlog"},
			{"fieldname": "sprint", "fieldtype": "Link", "label": "Sprint", "options": "AP Sprint"},
			
			{"fieldname": "section_break_7", "fieldtype": "Section Break", "label": "User Story"},
			{"fieldname": "user_story", "fieldtype": "Text", "label": "User Story (As a... I want... So that...)", "reqd": 1},
			{"fieldname": "acceptance_criteria", "fieldtype": "Text", "label": "Acceptance Criteria"},
			
			{"fieldname": "section_break_10", "fieldtype": "Section Break", "label": "Details"},
			{"fieldname": "story_points", "fieldtype": "Int", "label": "Story Points"},
			{"fieldname": "priority", "fieldtype": "Select", "label": "Priority", "options": "Low\\nMedium\\nHigh\\nCritical", "default": "Medium", "in_list_view": 1},
			{"fieldname": "column_break_13", "fieldtype": "Column Break"},
			{"fieldname": "assigned_to", "fieldtype": "Link", "label": "Assigned To", "options": "User"},
			{"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Backlog\\nSprint Backlog\\nIn Progress\\nTesting\\nDone", "default": "Backlog", "in_list_view": 1},
		],
		"autoname": "field:story_id",
		"track_changes": 1,
	},
	
	"AP Task": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "task_id", "fieldtype": "Data", "label": "Task ID", "reqd": 1, "in_list_view": 1},
			{"fieldname": "title", "fieldtype": "Data", "label": "Title", "reqd": 1, "in_list_view": 1},
			{"fieldname": "column_break_4", "fieldtype": "Column Break"},
			{"fieldname": "parent_type", "fieldtype": "Link", "label": "Parent Type", "options": "DocType"},
			{"fieldname": "parent_name", "fieldtype": "Dynamic Link", "label": "Parent", "options": "parent_type"},
			
			{"fieldname": "section_break_7", "fieldtype": "Section Break", "label": "Description"},
			{"fieldname": "description", "fieldtype": "Text Editor", "label": "Description"},
			
			{"fieldname": "section_break_9", "fieldtype": "Section Break", "label": "Assignment & Status"},
			{"fieldname": "assigned_to", "fieldtype": "Link", "label": "Assigned To", "options": "User", "in_list_view": 1},
			{"fieldname": "priority", "fieldtype": "Select", "label": "Priority", "options": "Low\\nMedium\\nHigh\\nCritical", "default": "Medium"},
			{"fieldname": "column_break_12", "fieldtype": "Column Break"},
			{"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "To Do\\nIn Progress\\nReview\\nDone\\nBlocked", "default": "To Do", "in_list_view": 1},
			{"fieldname": "blocked_reason", "fieldtype": "Text", "label": "Blocked Reason"},
			
			{"fieldname": "section_break_15", "fieldtype": "Section Break", "label": "Effort"},
			{"fieldname": "estimated_hours", "fieldtype": "Float", "label": "Estimated Hours"},
			{"fieldname": "actual_hours", "fieldtype": "Float", "label": "Actual Hours"},
			{"fieldname": "column_break_18", "fieldtype": "Column Break"},
			{"fieldname": "start_date", "fieldtype": "Date", "label": "Start Date"},
			{"fieldname": "end_date", "fieldtype": "Date", "label": "End Date"},
		],
		"autoname": "field:task_id",
		"track_changes": 1,
	},
	
	"AP Agile Board": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "board_name", "fieldtype": "Data", "label": "Board Name", "reqd": 1, "in_list_view": 1},
			{"fieldname": "column_break_3", "fieldtype": "Column Break"},
			{"fieldname": "board_type", "fieldtype": "Select", "label": "Board Type", "options": "Kanban\\nScrum", "default": "Kanban", "in_list_view": 1},
			{"fieldname": "sprint", "fieldtype": "Link", "label": "Sprint", "options": "AP Sprint"},
			
			{"fieldname": "section_break_6", "fieldtype": "Section Break", "label": "Columns"},
			{"fieldname": "columns", "fieldtype": "Table", "label": "Columns", "options": "AP Board Column"},
		],
		"autoname": "field:board_name",
	},
	
	"AP Board Column": {
		"fields": [
			{"fieldname": "column_name", "fieldtype": "Data", "label": "Column Name", "in_list_view": 1, "reqd": 1},
			{"fieldname": "status_mapping", "fieldtype": "Data", "label": "Status Mapping", "in_list_view": 1},
			{"fieldname": "wip_limit", "fieldtype": "Int", "label": "WIP Limit", "in_list_view": 1},
		],
		"istable": 1,
	},
}

# Waterfall Doctypes
WATERFALL_DOCTYPES = {
	"AP Phase": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "phase_name", "fieldtype": "Data", "label": "Phase Name", "reqd": 1, "in_list_view": 1},
			{"fieldname": "column_break_3", "fieldtype": "Column Break"},
			{"fieldname": "phase_type", "fieldtype": "Select", "label": "Phase Type", "options": "Initiation\\nPlanning\\nExecution\\nTesting\\nDeployment\\nClosure", "in_list_view": 1},
			{"fieldname": "sequence", "fieldtype": "Int", "label": "Sequence", "reqd": 1},
			
			{"fieldname": "section_break_6", "fieldtype": "Section Break", "label": "Dates"},
			{"fieldname": "start_date", "fieldtype": "Date", "label": "Start Date", "reqd": 1},
			{"fieldname": "end_date", "fieldtype": "Date", "label": "End Date", "reqd": 1},
			{"fieldname": "column_break_9", "fieldtype": "Column Break"},
			{"fieldname": "baseline_start_date", "fieldtype": "Date", "label": "Baseline Start Date"},
			{"fieldname": "baseline_end_date", "fieldtype": "Date", "label": "Baseline End Date"},
			
			{"fieldname": "section_break_12", "fieldtype": "Section Break", "label": "Phase Gate"},
			{"fieldname": "phase_gate_criteria", "fieldtype": "Text", "label": "Phase Gate Criteria"},
			{"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Not Started\\nIn Progress\\nGate Review\\nCompleted", "default": "Not Started", "in_list_view": 1},
			
			{"fieldname": "section_break_15", "fieldtype": "Section Break", "label": "Dependencies"},
			{"fieldname": "predecessor_phase", "fieldtype": "Link", "label": "Predecessor Phase", "options": "AP Phase"},
		],
		"autoname": "field:phase_name",
		"track_changes": 1,
	},
	
	"AP Milestone": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "milestone_name", "fieldtype": "Data", "label": "Milestone Name", "reqd": 1, "in_list_view": 1},
			{"fieldname": "column_break_3", "fieldtype": "Column Break"},
			{"fieldname": "phase", "fieldtype": "Link", "label": "Phase", "options": "AP Phase"},
			{"fieldname": "is_critical", "fieldtype": "Check", "label": "Is Critical Path"},
			
			{"fieldname": "section_break_6", "fieldtype": "Section Break", "label": "Description"},
			{"fieldname": "description", "fieldtype": "Text", "label": "Description"},
			{"fieldname": "deliverables", "fieldtype": "Text", "label": "Deliverables"},
			
			{"fieldname": "section_break_9", "fieldtype": "Section Break", "label": "Dates"},
			{"fieldname": "target_date", "fieldtype": "Date", "label": "Target Date", "reqd": 1},
			{"fieldname": "actual_date", "fieldtype": "Date", "label": "Actual Date"},
			{"fieldname": "column_break_12", "fieldtype": "Column Break"},
			{"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Planned\\nIn Progress\\nAchieved\\nMissed", "default": "Planned", "in_list_view": 1},
		],
		"autoname": "field:milestone_name",
		"track_changes": 1,
	},
	
	"AP Dependency": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			
			{"fieldname": "section_break_2", "fieldtype": "Section Break", "label": "Predecessor"},
			{"fieldname": "predecessor_type", "fieldtype": "Link", "label": "Predecessor Type", "options": "DocType", "reqd": 1},
			{"fieldname": "predecessor", "fieldtype": "Dynamic Link", "label": "Predecessor", "options": "predecessor_type", "reqd": 1, "in_list_view": 1},
			
			{"fieldname": "section_break_5", "fieldtype": "Section Break", "label": "Successor"},
			{"fieldname": "successor_type", "fieldtype": "Link", "label": "Successor Type", "options": "DocType", "reqd": 1},
			{"fieldname": "successor", "fieldtype": "Dynamic Link", "label": "Successor", "options": "successor_type", "reqd": 1, "in_list_view": 1},
			
			{"fieldname": "section_break_8", "fieldtype": "Section Break", "label": "Dependency Details"},
			{"fieldname": "dependency_type", "fieldtype": "Select", "label": "Dependency Type", "options": "Finish-to-Start\\nStart-to-Start\\nFinish-to-Finish\\nStart-to-Finish", "default": "Finish-to-Start", "in_list_view": 1},
			{"fieldname": "lag_days", "fieldtype": "Int", "label": "Lag Days", "default": "0"},
		],
		"autoname": "format:DEP-{#####}",
	},
}

# Lean Doctypes
LEAN_DOCTYPES = {
	"AP Value Stream": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "value_stream_name", "fieldtype": "Data", "label": "Value Stream Name", "reqd": 1, "in_list_view": 1},
			
			{"fieldname": "section_break_3", "fieldtype": "Section Break", "label": "Description"},
			{"fieldname": "description", "fieldtype": "Text", "label": "Description"},
			
			{"fieldname": "section_break_5", "fieldtype": "Section Break", "label": "Boundaries"},
			{"fieldname": "start_activity", "fieldtype": "Data", "label": "Start Activity"},
			{"fieldname": "end_activity", "fieldtype": "Data", "label": "End Activity"},
		],
		"autoname": "field:value_stream_name",
	},
	
	"AP Lean Activity": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "value_stream", "fieldtype": "Link", "label": "Value Stream", "options": "AP Value Stream", "reqd": 1, "in_list_view": 1},
			{"fieldname": "activity_name", "fieldtype": "Data", "label": "Activity Name", "reqd": 1, "in_list_view": 1},
			{"fieldname": "column_break_4", "fieldtype": "Column Break"},
			{"fieldname": "activity_type", "fieldtype": "Select", "label": "Activity Type", "options": "Value-Adding\\nNon-Value-Adding Necessary\\nWaste", "default": "Value-Adding", "in_list_view": 1},
			{"fieldname": "sequence", "fieldtype": "Int", "label": "Sequence"},
			
			{"fieldname": "section_break_7", "fieldtype": "Section Break", "label": "Time Metrics"},
			{"fieldname": "cycle_time", "fieldtype": "Float", "label": "Cycle Time (minutes)"},
			{"fieldname": "wait_time", "fieldtype": "Float", "label": "Wait Time (minutes)"},
			{"fieldname": "column_break_10", "fieldtype": "Column Break"},
			{"fieldname": "lead_time", "fieldtype": "Float", "label": "Lead Time (minutes)", "read_only": 1},
		],
		"autoname": "format:{value_stream}-{activity_name}",
	},
	
	"AP Waste Log": {
		"fields": [
			{"fieldname": "project", "fieldtype": "Link", "label": "Project", "options": "AP Project", "reqd": 1, "in_list_view": 1},
			{"fieldname": "activity", "fieldtype": "Link", "label": "Activity", "options": "AP Lean Activity", "in_list_view": 1},
			{"fieldname": "column_break_3", "fieldtype": "Column Break"},
			{"fieldname": "waste_type", "fieldtype": "Select", "label": "Waste Type", "options": "Transport\\nInventory\\nMotion\\nWaiting\\nOverproduction\\nOver-Processing\\nDefects\\nUnused Talent", "reqd": 1, "in_list_view": 1},
			{"fieldname": "impact", "fieldtype": "Select", "label": "Impact", "options": "Low\\nMedium\\nHigh", "default": "Medium"},
			
			{"fieldname": "section_break_6", "fieldtype": "Section Break", "label": "Description"},
			{"fieldname": "description", "fieldtype": "Text", "label": "Description", "reqd": 1},
			
			{"fieldname": "section_break_8", "fieldtype": "Section Break", "label": "Action Plan"},
			{"fieldname": "elimination_plan", "fieldtype": "Text", "label": "Elimination Plan"},
			{"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Identified\\nAction Planned\\nIn Progress\\nEliminated", "default": "Identified", "in_list_view": 1},
		],
		"autoname": "format:WASTE-{#####}",
		"track_changes": 1,
	},
}

# Merge all doctypes
ALL_DOCTYPES = {**DOCTYPES, **AGILE_DOCTYPES, **WATERFALL_DOCTYPES, **LEAN_DOCTYPES}


def snake_case(name):
	"""Convert name to snake_case"""
	import re
	s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
	return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower().replace(' ', '_')


def create_doctype_json(name, config):
	"""Create doctype JSON file"""
	doctype_json = {
		"actions": [],
		"allow_rename": 1,
		"creation": "2025-12-06 10:00:00.000000",
		"doctype": "DocType",
		"engine": "InnoDB",
		"field_order": [f["fieldname"] for f in config["fields"]],
		"fields": config["fields"],
		"index_web_pages_for_search": 1,
		"links": [],
		"modified": "2025-12-06 10:00:00.000000",
		"modified_by": "Administrator",
		"module": "Advanced Projects",
		"name": name,
		"owner": "Administrator",
		"permissions": [
			{
				"create": 1,
				"delete": 1,
				"email": 1,
				"print": 1,
				"read": 1,
				"role": "System Manager",
				"share": 1,
				"write": 1
			}
		],
		"sort_field": "modified",
		"sort_order": "DESC",
		"states": [],
	}
	
	# Add optional configs
	if "autoname" in config:
		doctype_json["autoname"] = config["autoname"]
	if "title_field" in config:
		doctype_json["title_field"] = config["title_field"]
	if "track_changes" in config:
		doctype_json["track_changes"] = config["track_changes"]
	if "is_tree" in config:
		doctype_json["is_tree"] = config["is_tree"]
	if "nsm_parent_field" in config:
		doctype_json["nsm_parent_field"] = config["nsm_parent_field"]
	if "istable" in config:
		doctype_json["istable"] = config["istable"]
	
	return doctype_json


def create_doctype_files(name, config):
	"""Create all files for a doctype"""
	folder_name = snake_case(name)
	folder_path = BASE_PATH / folder_name
	
	# Create directory
	folder_path.mkdir(parents=True, exist_ok=True)
	print(f"Creating {name} in {folder_path}")
	
	# Create JSON file
	json_path = folder_path / f"{folder_name}.json"
	with open(json_path, 'w') as f:
		json.dump(create_doctype_json(name, config), f, indent=1)
	
	# Create Python file
	class_name = name.replace(" ", "").replace("AP", "AP")
	py_content = PY_TEMPLATE.format(
		class_name=class_name,
		docstring=f'"""{name} controller"""'
	)
	py_path = folder_path / f"{folder_name}.py"
	with open(py_path, 'w') as f:
		f.write(py_content)
	
	# Create JS file (only for non-table doctypes)
	if not config.get("istable"):
		js_content = JS_TEMPLATE.format(doctype_name=name)
		js_path = folder_path / f"{folder_name}.js"
		with open(js_path, 'w') as f:
			f.write(js_content)
	
	# Create test file
	test_content = TEST_TEMPLATE.format(
		class_name=class_name,
		method_name=folder_name
	)
	test_path = folder_path / f"test_{folder_name}.py"
	with open(test_path, 'w') as f:
		f.write(test_content)
	
	# Create __init__.py
	init_path = folder_path / "__init__.py"
	with open(init_path, 'w') as f:
		f.write(INIT_TEMPLATE)
	
	print(f"✓ Created {name}")


def main():
	"""Generate all doctypes"""
	print("=" * 60)
	print("Advanced Projects Doctype Generator")
	print("=" * 60)
	print(f"\nGenerating {len(ALL_DOCTYPES)} doctypes...\n")
	
	for name, config in ALL_DOCTYPES.items():
		try:
			create_doctype_files(name, config)
		except Exception as e:
			print(f"✗ Error creating {name}: {e}")
	
	print("\n" + "=" * 60)
	print(f"✓ Successfully generated {len(ALL_DOCTYPES)} doctypes")
	print("=" * 60)
	print("\nNext steps:")
	print("1. Run: bench --site [site-name] migrate")
	print("2. Access Advanced Projects module in ERPNext")
	print("=" * 60)


if __name__ == "__main__":
	main()
