#!/usr/bin/env python3
import frappe

frappe.init(site='zain.conanacademy.com')
frappe.connect()

try:
    # Check if AP Settings exists
    if not frappe.db.exists('AP Settings', 'AP Settings'):
        print("Creating AP Settings document...")
        
        # Create default settings
        doc = frappe.get_doc({
            'doctype': 'AP Settings',
            'enabled_methodologies': 'Agile, Waterfall, Lean, Hybrid',
            'default_currency': 'USD',
            'setup_completed': 0,
            'enable_time_tracking': 1,
            'enable_resource_management': 1,
            'enable_budget_tracking': 1,
            'enable_risk_management': 1
        })
        doc.insert(ignore_permissions=True)
        frappe.db.commit()
        
        print("✅ AP Settings created successfully!")
        print("   Access it at: https://zain.conanacademy.com/app/ap-settings")
    else:
        print("✅ AP Settings already exists")
        
        # Get current settings
        settings = frappe.get_doc('AP Settings', 'AP Settings')
        print(f"   Setup Completed: {settings.setup_completed}")
        print(f"   Enabled Methodologies: {settings.enabled_methodologies or 'None selected'}")
        print("")
        print("   Access it at: https://zain.conanacademy.com/app/ap-settings")
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    
frappe.destroy()
