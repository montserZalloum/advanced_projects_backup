# Advanced Projects - Quick Command Reference

## 🚀 Installation Commands

### Install App on Site
```bash
cd /home/zalloum/frappe-bench-env/frappe-bench
bench --site zain.conanacademy.com install-app advanced_projects
```

### Run Migrations
```bash
bench --site zain.conanacademy.com migrate
```

### Clear Cache
```bash
bench --site zain.conanacademy.com clear-cache
```

### Build Assets
```bash
# Build specific app
bench build --app advanced_projects

# Or build all
bench build
```

### Restart Services
```bash
# Development mode
bench restart

# Production (supervisor)
sudo supervisorctl restart all
```

## 🔧 Development Commands

### Create New Doctype (if needed)
```bash
bench --site zain.conanacademy.com console
```
Then in console:
```python
from frappe.core.doctype.doctype.doctype import DocType
# Create doctype programmatically
```

### Check App Status
```bash
bench version
bench --site zain.conanacademy.com list-apps
```

### View Logs
```bash
# Frappe logs
tail -f logs/frappe.log

# Database logs
tail -f logs/database.log

# Worker logs
tail -f logs/worker.log

# All logs
tail -f logs/*.log
```

### Database Console
```bash
bench --site zain.conanacademy.com mariadb
```

### Python Console
```bash
bench --site zain.conanacademy.com console
```

## 🗄️ Database Commands

### Backup Site
```bash
bench --site zain.conanacademy.com backup
```

### Restore Site
```bash
bench --site zain.conanacademy.com restore [backup-file]
```

### Reset Permissions
```bash
bench --site zain.conanacademy.com console
```
Then:
```python
frappe.db.sql("DELETE FROM `tabCustom DocPerm` WHERE parent LIKE 'AP %'")
frappe.db.commit()
```

## 📊 Useful Queries

### Check Installed Apps
```bash
bench --site zain.conanacademy.com console
```
```python
frappe.get_installed_apps()
```

### Count Records
```python
frappe.db.count("AP Project")
frappe.db.count("AP Sprint", {"status": "Active"})
```

### Get Settings
```python
settings = frappe.get_single("AP Settings")
print(settings.enabled_methodologies)
```

## 🔄 Update Commands

### Update App
```bash
cd /home/zalloum/frappe-bench-env/frappe-bench
bench update --app advanced_projects
```

### Pull Latest Code (if using git)
```bash
cd apps/advanced_projects
git pull origin main
cd ../..
bench migrate
bench restart
```

## 🧪 Testing Commands

### Run Tests
```bash
bench --site zain.conanacademy.com run-tests --app advanced_projects
```

### Run Specific Test
```bash
bench --site zain.conanacademy.com run-tests --doctype "AP Project"
```

## 🎨 Frontend Commands

### Watch for Changes (Development)
```bash
bench watch
```

### Build Production
```bash
bench build --production
```

## 📦 Export/Import

### Export Fixtures
```bash
bench --site zain.conanacademy.com export-fixtures
```

### Import Fixtures
```bash
bench --site zain.conanacademy.com import-fixtures
```

## 🔐 Permission Commands

### Reset Permissions Cache
```bash
bench --site zain.conanacademy.com clear-cache
bench --site zain.conanacademy.com console
```
```python
frappe.clear_cache()
```

### Add User to Role
```python
user = frappe.get_doc("User", "user@example.com")
user.add_roles("AP Project Manager")
user.save()
```

## 🚨 Troubleshooting Commands

### Check Error Logs
```bash
tail -100 logs/frappe.log
tail -100 logs/worker.error.log
```

### Rebuild Search Index
```bash
bench --site zain.conanacademy.com rebuild-global-search
```

### Sync Doctypes
```bash
bench --site zain.conanacademy.com reload-doctype "AP Project"
```

### Reset Module
```bash
bench --site zain.conanacademy.com console
```
```python
# Reinstall app (careful - this removes data!)
# frappe.uninstall_app("advanced_projects")
# frappe.install_app("advanced_projects")
```

## 📋 Quick Installation Script

Create a file `install_advanced_projects.sh`:

```bash
#!/bin/bash

SITE="zain.conanacademy.com"
BENCH_DIR="/home/zalloum/frappe-bench-env/frappe-bench"

cd $BENCH_DIR

echo "🚀 Installing Advanced Projects..."
bench --site $SITE install-app advanced_projects

echo "📊 Running migrations..."
bench --site $SITE migrate

echo "🗑️  Clearing cache..."
bench --site $SITE clear-cache

echo "🎨 Building assets..."
bench build --app advanced_projects

echo "🔄 Restarting services..."
bench restart

echo "✅ Installation complete!"
echo "🌐 Access your site at: http://$SITE"
echo "📚 Read INSTALLATION_GUIDE.md for usage instructions"
```

Make it executable:
```bash
chmod +x install_advanced_projects.sh
./install_advanced_projects.sh
```

## 🔍 Verification Commands

### Verify Installation
```bash
bench --site zain.conanacademy.com console
```
```python
# Check if app is installed
print("advanced_projects" in frappe.get_installed_apps())

# Check if doctypes exist
print(frappe.db.exists("DocType", "AP Project"))
print(frappe.db.exists("DocType", "AP Settings"))

# Check settings
settings = frappe.get_single("AP Settings")
print(f"Setup completed: {settings.setup_completed}")
print(f"Methodologies: {settings.enabled_methodologies}")

# Count doctypes
doctypes = frappe.db.sql("""
    SELECT name FROM `tabDocType` 
    WHERE name LIKE 'AP %' 
    ORDER BY name
""", as_dict=1)
print(f"Total AP Doctypes: {len(doctypes)}")
for dt in doctypes:
    print(f"  - {dt.name}")
```

### Check Permissions
```python
# Check roles
roles = frappe.db.sql("""
    SELECT name FROM `tabRole` 
    WHERE name LIKE 'AP %'
""", as_dict=1)
print(f"AP Roles: {[r.name for r in roles]}")

# Check a user's roles
user_roles = frappe.get_roles("Administrator")
ap_roles = [r for r in user_roles if r.startswith("AP")]
print(f"AP Roles for Administrator: {ap_roles}")
```

## 📝 Notes

- Always backup before major operations
- Test in development environment first
- Replace `zain.conanacademy.com` with your actual site name
- Use `--force` flag carefully (it can override data)
- Check logs if commands fail

## 🆘 Emergency Commands

### Rollback Migration
```bash
# Not recommended, but if needed:
bench --site zain.conanacademy.com migrate --skip-failing
```

### Force Reinstall (DESTRUCTIVE - removes data)
```bash
bench --site zain.conanacademy.com uninstall-app advanced_projects --force
bench --site zain.conanacademy.com install-app advanced_projects
```

### Reset to Factory Settings
```bash
# Remove all AP records (CAREFUL!)
bench --site zain.conanacademy.com console
```
```python
# Delete all AP Project records
frappe.db.sql("DELETE FROM `tabAP Project`")
frappe.db.commit()

# Or reset settings
settings = frappe.get_single("AP Settings")
settings.setup_completed = 0
settings.enabled_methodologies = ""
settings.save()
```
