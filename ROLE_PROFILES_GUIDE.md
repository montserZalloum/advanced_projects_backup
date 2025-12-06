# 👥 Advanced Projects - Role Profiles Guide

## ✅ Role Profiles Created

Four role profiles have been created for Advanced Projects:

### 1. **AP Stakeholder** 📊
**For**: External stakeholders, sponsors, clients who need visibility  
**Can**:
- ✓ View projects and their status
- ✓ View risks, issues, and change requests  
- ✓ View milestones and sprint progress
- ✓ Print reports
- ✓ Receive email notifications

**Cannot**:
- ✗ Create or edit projects
- ✗ Modify tasks or schedules
- ✗ Delete records
- ✗ Access settings

**Access Level**: Read-Only

---

### 2. **AP Team Member** 👨‍💻
**For**: Team members working on projects  
**Can**:
- ✓ View all projects
- ✓ Create and update tasks
- ✓ Log time on tasks
- ✓ Update user stories
- ✓ View and update sprints
- ✓ Log issues
- ✓ Update WBS elements

**Cannot**:
- ✗ Delete projects
- ✗ Modify project settings
- ✗ Manage risks (view only)
- ✗ Approve change requests

**Access Level**: Read + Write (limited)

---

### 3. **AP Project Manager** 🎯
**For**: Project managers running projects  
**Can**:
- ✓ Full control over projects
- ✓ Create and manage all project elements
- ✓ Assign tasks to team members
- ✓ Manage risks and issues
- ✓ Approve/reject change requests
- ✓ Create and manage sprints
- ✓ Track budgets and resources
- ✓ Generate reports

**Cannot**:
- ✗ Modify global settings (AP Settings)
- ✗ Delete system configuration

**Access Level**: Full Project Management

---

### 4. **AP Administrator** 👑
**For**: System administrators, PMO leads  
**Can**:
- ✓ Everything a Project Manager can do
- ✓ Configure AP Settings
- ✓ Manage methodologies
- ✓ Set up templates
- ✓ Configure permissions
- ✓ Access all system features

**Access Level**: Full Administrative

---

## 🔧 How to Assign Role Profiles to Users

### Method 1: Via User Form (Recommended)

1. **Go to User List**:
   ```
   https://zain.conanacademy.com/app/user
   ```

2. **Open the user** you want to assign

3. **Find "Role Profile" field** (usually near the top)

4. **Select one of**:
   - AP Stakeholder
   - AP Team Member
   - AP Project Manager
   - AP Administrator

5. **Save** the user

### Method 2: Via Roles Table

1. **Open the user**

2. **Scroll to "Roles" table**

3. **Add row** and select:
   - `AP Stakeholder` (for stakeholders)
   - `AP Team Member` (for team members)
   - `AP Project Manager` (for managers)
   - `AP Administrator` (for admins)

4. **Also ensure** "Desk User" role is checked

5. **Save**

---

## 📋 Quick Assignment Guide

### For a Stakeholder User:

```
User → Role Profile: "AP Stakeholder"
```

**They will get**:
- Read-only access to projects
- Can view reports and dashboards
- Cannot modify anything

### For a Team Member User:

```
User → Role Profile: "AP Team Member"
```

**They will get**:
- Can work on tasks
- Can log time
- Can update their assignments
- Limited project visibility

### For a Project Manager User:

```
User → Role Profile: "AP Project Manager"
```

**They will get**:
- Full project management capabilities
- Can create and manage projects
- Can assign tasks
- Can track all metrics

### For an Admin User:

```
User → Role Profile: "AP Administrator"
```

**They will get**:
- Complete system access
- Can configure settings
- Can manage all projects
- Can set up templates

---

## 🔗 Quick Links

- **User List**: https://zain.conanacademy.com/app/user
- **Role Profile List**: https://zain.conanacademy.com/app/role-profile
- **AP Stakeholder Profile**: https://zain.conanacademy.com/app/role-profile/AP%20Stakeholder
- **AP Team Member Profile**: https://zain.conanacademy.com/app/role-profile/AP%20Team%20Member
- **AP Project Manager Profile**: https://zain.conanacademy.com/app/role-profile/AP%20Project%20Manager
- **AP Administrator Profile**: https://zain.conanacademy.com/app/role-profile/AP%20Administrator

---

## 💡 Best Practices

1. **Use Role Profiles** instead of individual role assignment for consistency

2. **Start with least privilege**: Assign Stakeholder, then upgrade if needed

3. **Review periodically**: Check who has what access

4. **Document assignments**: Keep a list of who has which role

5. **Use groups**: For organizations with many users, consider role-based groups

---

## 🎯 Example User Assignments

### Scenario 1: Client Wants Visibility
**User**: client@example.com  
**Assign**: AP Stakeholder  
**Result**: Can view all project details but cannot modify

### Scenario 2: Developer Joins Team
**User**: developer@example.com  
**Assign**: AP Team Member  
**Result**: Can work on assigned tasks and log time

### Scenario 3: Promote Team Member to Manager
**User**: senior-dev@example.com  
**Change to**: AP Project Manager  
**Result**: Can now manage entire projects

### Scenario 4: PMO Director
**User**: pmo@example.com  
**Assign**: AP Administrator  
**Result**: Full system access and configuration

---

## ✅ Verification

After assigning a role profile:

1. **Ask user to login**
2. **Check if they see** "Advanced Projects" module
3. **Test permissions**:
   - Stakeholder: Can they only view?
   - Team Member: Can they create tasks?
   - Manager: Can they create projects?
   - Admin: Can they access settings?

---

## 🆘 Troubleshooting

**User can't see Advanced Projects module?**
- Ensure "Desk User" role is assigned
- Check Role Profile is saved
- Clear browser cache (Ctrl+Shift+R)

**User has too much/little access?**
- Review the Role Profile assignment
- Check individual roles in Roles table
- Use the correct profile for their job function

**Changes not taking effect?**
- Logout and login again
- Clear cache
- Check if multiple conflicting roles exist

---

**Role Profiles are ready! Assign them to your users now! 🎉**
