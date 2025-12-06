#!/bin/bash
# Start the First Launch Wizard for Advanced Projects

echo "========================================"
echo "Advanced Projects - Start Setup Wizard"
echo "========================================"
echo ""
echo "To start the wizard, follow these steps:"
echo ""
echo "1. Log into your ERPNext site:"
echo "   https://zain.conanacademy.com"
echo ""
echo "2. Open AP Settings in one of these ways:"
echo ""
echo "   METHOD 1 - Via Search Bar:"
echo "   - Press Ctrl+K (or Cmd+K on Mac)"
echo "   - Type: AP Settings"
echo "   - Click on 'AP Settings'"
echo ""
echo "   METHOD 2 - Via Module:"
echo "   - Click on 'Advanced Projects' module"
echo "   - Find 'AP Settings' in the list"
echo "   - Click to open"
echo ""
echo "   METHOD 3 - Direct URL:"
echo "   - Go to: https://zain.conanacademy.com/app/ap-settings"
echo ""
echo "3. Configure the wizard:"
echo "   - Enabled Methodologies: Select your methodologies"
echo "     (Agile, Waterfall, Lean, Hybrid)"
echo "   - Default Currency: Set your currency"
echo "   - Setup Completed: Check this when done"
echo "   - Click 'Save'"
echo ""
echo "========================================"
echo ""

# Alternatively, create a default settings if it doesn't exist
cd /home/zalloum/frappe-bench-env/frappe-bench

echo "Creating default AP Settings document..."
su - zalloum -c "cd /home/zalloum/frappe-bench-env/frappe-bench && bench --site zain.conanacademy.com console" <<PYTHON
import frappe
frappe.connect()

try:
    # Check if AP Settings exists
    if not frappe.db.exists('AP Settings', 'AP Settings'):
        # Create default settings
        doc = frappe.get_doc({
            'doctype': 'AP Settings',
            'name': 'AP Settings',
            'enabled_methodologies': 'Agile,Waterfall,Lean,Hybrid',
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
        print("   Access it at: https://zain.conanacademy.com/app/ap-settings")
except Exception as e:
    print(f"❌ Error: {e}")
    
frappe.destroy()
PYTHON

echo ""
echo "========================================"
echo "Setup complete! Access the settings at:"
echo "https://zain.conanacademy.com/app/ap-settings"
echo "========================================"
