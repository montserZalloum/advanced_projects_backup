#!/usr/bin/env python3
"""Create Stakeholder Role Profile for Advanced Projects"""

import frappe

def create_stakeholder_role_profile():
    """Create Role Profile for Stakeholders"""
    
    frappe.init(site='zain.conanacademy.com')
    frappe.connect()
    
    try:
        # Check if Role Profile already exists
        if frappe.db.exists('Role Profile', 'AP Stakeholder'):
            print("✓ Role Profile 'AP Stakeholder' already exists")
            profile = frappe.get_doc('Role Profile', 'AP Stakeholder')
        else:
            # Create new Role Profile
            profile = frappe.get_doc({
                'doctype': 'Role Profile',
                'role_profile': 'AP Stakeholder',
                'roles': [
                    # Core Advanced Projects role
                    {'role': 'AP Stakeholder'},
                    
                    # Basic Frappe/ERPNext roles needed for navigation
                    {'role': 'All'},
                    {'role': 'Desk User'},
                    
                    # Optional: Add these if you want stakeholders to see basic ERPNext modules
                    # {'role': 'Projects User'},
                ]
            })
            profile.insert(ignore_permissions=True)
            print("✓ Created Role Profile: AP Stakeholder")
        
        # Display the profile details
        print("\n" + "="*60)
        print("Role Profile: AP Stakeholder")
        print("="*60)
        print("\nIncluded Roles:")
        for role in profile.roles:
            print(f"  - {role.role}")
        
        print("\n" + "="*60)
        print("Permissions for AP Stakeholder:")
        print("="*60)
        print("\nRead-Only Access To:")
        print("  - AP Project (view project details)")
        print("  - AP Risk Register (view risks)")
        print("  - AP Issue Log (view issues)")
        print("  - AP Change Request (view change requests)")
        print("  - AP Milestone (view milestones)")
        print("  - AP Sprint (view sprint progress)")
        print("  - AP Communication Log (view communications)")
        print("  - AP Stakeholder (view stakeholder list)")
        
        print("\nCan:")
        print("  ✓ View projects and their status")
        print("  ✓ View reports and dashboards")
        print("  ✓ Receive email notifications")
        print("  ✓ Print reports")
        
        print("\nCannot:")
        print("  ✗ Create or edit projects")
        print("  ✗ Modify tasks or schedules")
        print("  ✗ Delete any records")
        print("  ✗ Access settings")
        
        frappe.db.commit()
        
        print("\n" + "="*60)
        print("HOW TO ASSIGN THIS ROLE PROFILE TO A USER:")
        print("="*60)
        print("\n1. Go to: User List")
        print("   https://zain.conanacademy.com/app/user")
        print("\n2. Open the stakeholder user")
        print("\n3. In 'Role Profile' field, select: AP Stakeholder")
        print("\n4. Save")
        print("\nOR assign individual role 'AP Stakeholder' in Roles table")
        print("\n" + "="*60)
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        frappe.destroy()

if __name__ == '__main__':
    create_stakeholder_role_profile()
