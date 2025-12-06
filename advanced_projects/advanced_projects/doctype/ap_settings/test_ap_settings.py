# -*- coding: utf-8 -*-
# Copyright (c) 2025, Corex and Contributors
# See license.txt

import frappe
import unittest


class TestAPSettings(unittest.TestCase):
	def test_ap_settings(self):
		# Test that settings can be created
		settings = frappe.get_single("AP Settings")
		settings.enabled_methodologies = "Agile,Waterfall"
		settings.save()
		self.assertTrue(settings.name)
