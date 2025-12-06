#!/usr/bin/env python3
import frappe

frappe.init(site='zain.conanacademy.com')
frappe.connect()

print("=" * 60)
print("ADVANCED PROJECTS - Installation Verification")
print("=" * 60)

# Check if app is installed
apps = frappe.get_installed_apps()
print(f"\n✓ App installed: {'advanced_projects' in apps}")

# Get all Advanced Projects doctypes
doctypes = frappe.get_all('DocType', 
    filters={'module': 'Advanced Projects'},
    fields=['name', 'custom'],
    order_by='name'
)

print(f"\n✓ Doctypes registered: {len(doctypes)}")
print("\nDoctypes list:")
for dt in doctypes:
    print(f"  - {dt.name}")

# Check if settings doctype exists
try:
    settings_meta = frappe.get_meta('AP Settings')
    print(f"\n✓ AP Settings doctype found with {len(settings_meta.fields)} fields")
except:
    print("\n✗ AP Settings doctype NOT found")

# Check if project doctype exists
try:
    project_meta = frappe.get_meta('AP Project')
    print(f"✓ AP Project doctype found with {len(project_meta.fields)} fields")
except:
    print("✗ AP Project doctype NOT found")

print("\n" + "=" * 60)
print("Installation verification complete!")
print("=" * 60)

frappe.destroy()
