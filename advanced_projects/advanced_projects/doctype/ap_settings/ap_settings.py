# Copyright (c) 2025, Corex and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class APSettings(Document):
	"""Settings for Advanced Projects module"""
	
	def validate(self):
		"""Validate settings"""
		if not self.enabled_methodologies:
			frappe.throw("Please select at least one methodology")
		
		# Clean up methodologies - remove trailing commas and empty values
		if self.enabled_methodologies:
			# Split by comma, strip whitespace, remove empty strings
			methodologies = [m.strip() for m in self.enabled_methodologies.split(",") if m.strip()]
			# Rejoin without trailing comma
			self.enabled_methodologies = ", ".join(methodologies)
	
	def on_update(self):
		"""Clear cache on settings update"""
		frappe.cache().delete_value("ap_enabled_methodologies")
	
	@staticmethod
	def get_enabled_methodologies():
		"""Get list of enabled methodologies"""
		methodologies = frappe.cache().get_value("ap_enabled_methodologies")
		
		if not methodologies:
			settings = frappe.get_single("AP Settings")
			if settings and settings.enabled_methodologies:
				methodologies = [m.strip() for m in settings.enabled_methodologies.split(",")]
				frappe.cache().set_value("ap_enabled_methodologies", methodologies)
			else:
				methodologies = []
		
		return methodologies
	
	@staticmethod
	def is_setup_completed():
		"""Check if initial setup is completed"""
		try:
			settings = frappe.get_single("AP Settings")
			return settings.setup_completed
		except Exception:
			return False
