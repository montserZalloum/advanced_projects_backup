# Copyright (c) 2025, Corex and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def after_install():
	"""Setup after app installation"""
	
	print("Setting up Advanced Projects...")
	
	# Create custom roles
	create_custom_roles()
	
	# Create default settings
	create_default_settings()
	
	# Setup permissions
	setup_permissions()
	
	# Create role profiles
	create_role_profiles()
	
	print("Advanced Projects setup complete!")


def create_custom_roles():
	"""Create custom roles for Advanced Projects"""
	
	roles = [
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
	
	for role in roles:
		if not frappe.db.exists("Role", role["role_name"]):
			frappe.get_doc(role).insert(ignore_permissions=True)
			print(f"Created role: {role['role_name']}")


def create_default_settings():
	"""Create default AP Settings"""
	
	if not frappe.db.exists("AP Settings", "AP Settings"):
		settings = frappe.new_doc("AP Settings")
		settings.enabled_methodologies = "Agile, Waterfall, Lean, Hybrid"
		settings.default_currency = "USD"
		settings.setup_completed = 0
		settings.enable_time_tracking = 1
		settings.enable_resource_management = 1
		settings.enable_budget_tracking = 1
		settings.enable_risk_management = 1
		settings.insert(ignore_permissions=True)
		frappe.db.commit()
		print("Created AP Settings with default methodologies")
	else:
		print("AP Settings already exists")


def setup_permissions():
	"""Setup permissions for doctypes"""
	
	# Permission mappings
	permissions = {
		"AP Project Manager": {
			"doctypes": [
				"AP Project", "AP Settings", "AP WBS Element", "AP Risk Register",
				"AP Issue Log", "AP Change Request", "AP Stakeholder",
				"AP Communication Plan", "AP Quality Plan", "AP Resource Plan",
				"AP Backlog", "AP Sprint", "AP User Story", "AP Task", "AP Agile Board",
				"AP Phase", "AP Milestone", "AP Dependency",
				"AP Value Stream", "AP Lean Activity", "AP Waste Log"
			],
			"perms": {
				"read": 1, "write": 1, "create": 1, "delete": 1,
				"submit": 0, "cancel": 0, "amend": 0, "print": 1, "email": 1, "share": 1
			}
		},
		"AP Team Member": {
			"doctypes": [
				"AP Project", "AP Task", "AP User Story", "AP Issue Log",
				"AP Sprint", "AP Backlog", "AP Agile Board", "AP WBS Element"
			],
			"perms": {
				"read": 1, "write": 1, "create": 1, "delete": 0,
				"submit": 0, "cancel": 0, "amend": 0, "print": 1, "email": 1, "share": 1
			}
		},
		"AP Stakeholder": {
			"doctypes": [
				"AP Project", "AP Risk Register", "AP Issue Log",
				"AP Change Request", "AP Milestone", "AP Sprint"
			],
			"perms": {
				"read": 1, "write": 0, "create": 0, "delete": 0,
				"submit": 0, "cancel": 0, "amend": 0, "print": 1, "email": 1, "share": 0
			}
		},
		"AP Administrator": {
			"doctypes": ["AP Settings"],
			"perms": {
				"read": 1, "write": 1, "create": 1, "delete": 1,
				"submit": 0, "cancel": 0, "amend": 0, "print": 1, "email": 1, "share": 1
			}
		}
	}
	
	for role, config in permissions.items():
		for doctype in config["doctypes"]:
			if frappe.db.exists("DocType", doctype):
				# Check if permission already exists
				existing = frappe.db.exists("Custom DocPerm", {
					"parent": doctype,
					"role": role
				})
				
				if not existing:
					perm = frappe.get_doc({
						"doctype": "Custom DocPerm",
						"parent": doctype,
						"parenttype": "DocType",
						"parentfield": "permissions",
						"role": role,
						**config["perms"]
					})
					perm.insert(ignore_permissions=True)
					print(f"Added {role} permission to {doctype}")
	
	frappe.db.commit()


def create_role_profiles():
	"""Create Role Profiles for different user types"""
	
	role_profiles = [
		{
			"role_profile": "AP Stakeholder",
			"roles": [
				{"role": "AP Stakeholder"},
				{"role": "Desk User"},
			]
		},
		{
			"role_profile": "AP Team Member",
			"roles": [
				{"role": "AP Team Member"},
				{"role": "Desk User"},
			]
		},
		{
			"role_profile": "AP Project Manager",
			"roles": [
				{"role": "AP Project Manager"},
				{"role": "AP Team Member"},
				{"role": "Desk User"},
			]
		},
		{
			"role_profile": "AP Administrator",
			"roles": [
				{"role": "AP Administrator"},
				{"role": "AP Project Manager"},
				{"role": "AP Team Member"},
				{"role": "System Manager"},
			]
		}
	]
	
	for profile_data in role_profiles:
		profile_name = profile_data["role_profile"]
		
		if not frappe.db.exists("Role Profile", profile_name):
			profile = frappe.get_doc({
				"doctype": "Role Profile",
				**profile_data
			})
			profile.insert(ignore_permissions=True)
			print(f"Created Role Profile: {profile_name}")
		else:
			print(f"Role Profile already exists: {profile_name}")
	
	frappe.db.commit()
