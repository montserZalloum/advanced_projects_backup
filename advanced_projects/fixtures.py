"""
Fixtures for Advanced Projects module
This file defines custom roles and their permissions
"""

# Custom roles for Advanced Projects
custom_roles = [
	{
		"doctype": "Role",
		"role_name": "AP Project Manager",
		"desk_access": 1,
	},
	{
		"doctype": "Role",
		"role_name": "AP Team Member",
		"desk_access": 1,
	},
	{
		"doctype": "Role",
		"role_name": "AP Stakeholder",
		"desk_access": 1,
	},
	{
		"doctype": "Role",
		"role_name": "AP Administrator",
		"desk_access": 1,
	},
]

# Define which doctypes each role can access
role_permissions = {
	"AP Project Manager": {
		"doctypes": [
			"AP Project", "AP Settings", "AP WBS Element", "AP Risk Register",
			"AP Issue Log", "AP Change Request", "AP Stakeholder",
			"AP Communication Plan", "AP Quality Plan", "AP Resource Plan",
			"AP Backlog", "AP Sprint", "AP User Story", "AP Task", "AP Agile Board",
			"AP Phase", "AP Milestone", "AP Dependency",
			"AP Value Stream", "AP Lean Activity", "AP Waste Log"
		],
		"permissions": {
			"read": 1, "write": 1, "create": 1, "delete": 1,
			"submit": 1, "cancel": 1, "amend": 1
		}
	},
	"AP Team Member": {
		"doctypes": [
			"AP Project", "AP Task", "AP User Story", "AP Issue Log",
			"AP Sprint", "AP Backlog", "AP Agile Board"
		],
		"permissions": {
			"read": 1, "write": 1, "create": 1
		}
	},
	"AP Stakeholder": {
		"doctypes": [
			"AP Project", "AP Risk Register", "AP Issue Log",
			"AP Change Request", "AP Milestone"
		],
		"permissions": {
			"read": 1
		}
	},
	"AP Administrator": {
		"doctypes": ["AP Settings"],
		"permissions": {
			"read": 1, "write": 1, "create": 1
		}
	}
}
