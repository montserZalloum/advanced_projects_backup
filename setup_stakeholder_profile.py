import frappe

def create_role_profile():
    """Create AP Stakeholder Role Profile"""
    
    if not frappe.db.exists('Role Profile', 'AP Stakeholder'):
        profile = frappe.get_doc({
            'doctype': 'Role Profile',
            'role_profile': 'AP Stakeholder',
            'roles': [
                {'role': 'AP Stakeholder'},
                {'role': 'Desk User'},
            ]
        })
        profile.insert(ignore_permissions=True)
        frappe.db.commit()
        print('✓ Created Role Profile: AP Stakeholder')
    else:
        print('✓ Role Profile already exists: AP Stakeholder')
    
    print('\nDirect link: https://zain.conanacademy.com/app/role-profile/AP%20Stakeholder')
    
    return "Done"

# Execute
create_role_profile()
