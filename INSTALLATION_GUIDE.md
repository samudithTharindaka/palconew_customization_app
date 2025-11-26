# Installation Guide - Palconew Customization App

This guide provides detailed instructions for installing and configuring the Palconew Customization App.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Installation Methods](#installation-methods)
3. [Post-Installation](#post-installation)
4. [Verification](#verification)
5. [Troubleshooting](#troubleshooting)
6. [Uninstallation](#uninstallation)

## Prerequisites

Before installing the Palconew Customization App, ensure you have:

### System Requirements
- Frappe Framework v14 or higher (v15 recommended)
- ERPNext (if using accounting and inventory features)
- Python 3.10 or higher
- bench CLI tool installed and configured

### Access Requirements
- SSH/Terminal access to your Frappe server
- Administrator access to your Frappe site
- Sufficient permissions to install apps

### Dependencies
The app requires only the Frappe framework. All dependencies will be automatically installed.

## Installation Methods

### Method 1: Installation from Local Path (Recommended for Development)

If you have the app source code locally:

```bash
# Navigate to your bench directory
cd /path/to/frappe-bench

# Get the app from local path
bench get-app /path/to/palconew_customization_app

# Install on your site
bench --site your-site-name install-app palconew_customization_app

# Migrate to create custom fields
bench --site your-site-name migrate
```

### Method 2: Installation from Git Repository

If the app is hosted in a Git repository:

```bash
# Navigate to your bench directory
cd /path/to/frappe-bench

# Get the app from Git
bench get-app https://github.com/your-org/palconew_customization_app.git

# Install on your site
bench --site your-site-name install-app palconew_customization_app

# Migrate to create custom fields
bench --site your-site-name migrate
```

### Method 3: Manual Installation

For advanced users who need custom installation:

```bash
# Navigate to apps directory
cd /path/to/frappe-bench/apps

# Clone or copy the app
git clone https://github.com/your-org/palconew_customization_app.git
# OR
cp -r /path/to/palconew_customization_app .

# Navigate back to bench
cd ..

# Add app to sites/apps.txt if not already added
echo "palconew_customization_app" >> sites/apps.txt

# Install on site
bench --site your-site-name install-app palconew_customization_app

# Migrate
bench --site your-site-name migrate
```

## Post-Installation

After successful installation, perform these steps:

### 1. Restart Bench

Restart your bench to ensure all changes are loaded:

```bash
bench restart
```

For production with supervisor:

```bash
sudo supervisorctl restart all
```

### 2. Clear Cache

Clear the site cache to ensure new fields are visible:

```bash
bench --site your-site-name clear-cache
bench --site your-site-name clear-website-cache
```

### 3. Rebuild Assets (if needed)

If you've made any frontend changes:

```bash
bench build --app palconew_customization_app
```

## Verification

Verify that the app is installed correctly:

### 1. Check App Installation

```bash
# List installed apps
bench --site your-site-name list-apps

# You should see 'palconew_customization_app' in the list
```

### 2. Verify Custom Fields

Log in to your site and check if custom fields are visible:

#### Sales Invoice
1. Go to: **Selling > Sales Invoice > New**
2. Check for these custom fields:
   - Child Customer Selection (below Customer)
   - Arabic Child Name
   - Comments
   - Is Bumped
   - Order Type

#### Customer
1. Go to: **Selling > Customer > New**
2. Check for these custom fields:
   - Arabic Name (below Customer Name)
   - Customer Code
   - English Name
   - Child Customer Tab (new tab)

#### Item
1. Go to: **Stock > Item > New**
2. Check for these custom fields:
   - Grade Tab (new tab)
   - Grade Selection
   - Arabic Name (in Details tab)

#### Employee
1. Go to: **HR > Employee > New**
2. Check for these custom fields:
   - Arabic Name
   - Designation Arabic
   - Social Affairs Data Section
   - Civil ID
   - Country (with Arabic country list)

### 3. Run Tests

Execute the test suite to ensure everything works:

```bash
# Run all tests
bench --site your-site-name run-tests --app palconew_customization_app

# Run with verbose output
bench --site your-site-name run-tests --app palconew_customization_app --verbose

# Run specific test class
bench --site your-site-name run-tests \
  --app palconew_customization_app \
  --module palconew_customization_app.tests.test_custom_fields \
  --test TestCustomFields
```

Expected output should show all tests passing:

```
Test Results:
✓ test_all_doctypes_present
✓ test_sales_invoice_fields_count
✓ test_customer_fields_count
... (more tests)
OK - All tests passed
```

### 4. Check Console for Errors

Open the browser console (F12) and check for any JavaScript errors related to custom fields.

## Troubleshooting

### Issue 1: App Not Found After Installation

**Problem**: `bench list-apps` doesn't show the app

**Solution**:
```bash
# Verify app is in apps directory
ls apps/ | grep palconew

# Reinstall if necessary
bench get-app /path/to/palconew_customization_app --skip-assets
bench --site your-site-name install-app palconew_customization_app --force
```

### Issue 2: Custom Fields Not Visible

**Problem**: Custom fields don't appear in forms

**Solution**:
```bash
# Clear cache
bench --site your-site-name clear-cache

# Reload doctype
bench --site your-site-name reload-doc core "Custom Field" --force

# Re-run migrate
bench --site your-site-name migrate --skip-failing

# Restart bench
bench restart
```

### Issue 3: Import Error

**Problem**: `ImportError: No module named palconew_customization_app`

**Solution**:
```bash
# Reinstall dependencies
pip install -e apps/palconew_customization_app

# Restart bench
bench restart
```

### Issue 4: Fixture Loading Failed

**Problem**: Fixtures fail to load during installation

**Solution**:
```bash
# Manually create custom fields
bench --site your-site-name console

# In Python console:
from palconew_customization_app.install import create_palconew_custom_fields
create_palconew_custom_fields()
exit()

# Restart
bench restart
```

### Issue 5: Permission Errors

**Problem**: Custom fields visible but not editable

**Solution**:
1. Check user permissions in: **Users > Role Permissions Manager**
2. Ensure roles have access to modify the doctypes
3. Clear cache after permission changes

### Issue 6: Database Migration Issues

**Problem**: Migration fails with database errors

**Solution**:
```bash
# Run migration with verbose output
bench --site your-site-name migrate --verbose

# If specific error persists, check logs
tail -f sites/your-site-name/logs/web.log

# Manual field creation (last resort)
bench --site your-site-name console
from palconew_customization_app.install import get_custom_fields
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields
create_custom_fields(get_custom_fields(), update=True)
```

## Uninstallation

To uninstall the app:

### Step 1: Backup Your Data

```bash
# Backup your site
bench --site your-site-name backup --with-files
```

### Step 2: Uninstall the App

```bash
# Uninstall from site
bench --site your-site-name uninstall-app palconew_customization_app

# Confirm when prompted
```

### Step 3: Remove Custom Fields (Optional)

**Warning**: This will delete all custom field data!

```bash
bench --site your-site-name console
```

In the Python console:

```python
import frappe

# List of doctypes with custom fields
doctypes = [
    'Sales Invoice', 'Customer', 'Item', 'Employee',
    'Payment Entry', 'Journal Entry', 'Purchase Invoice',
    'Purchase Receipt', 'Supplier'
]

# Delete custom fields
for dt in doctypes:
    custom_fields = frappe.get_all(
        'Custom Field',
        filters={'dt': dt, 'fieldname': ['like', 'custom_%']},
        pluck='name'
    )
    
    for cf in custom_fields:
        frappe.delete_doc('Custom Field', cf)
        print(f"Deleted: {cf}")

frappe.db.commit()
print("All custom fields removed")
exit()
```

### Step 4: Clean Up

```bash
# Clear cache
bench --site your-site-name clear-cache

# Restart bench
bench restart
```

## Post-Installation Configuration

### Optional: Customize Field Properties

After installation, you can customize field properties via:

1. **Desk Interface**:
   - Go to: **Customize Form**
   - Select the DocType
   - Find your custom field
   - Modify properties as needed
   - Save

2. **Programmatically**:
   ```python
   import frappe
   
   cf = frappe.get_doc('Custom Field', 'Customer-custom_arabic_name')
   cf.reqd = 1  # Make field mandatory
   cf.save()
   ```

### Optional: Add Custom Scripts

You can add client-side scripts for enhanced functionality:

1. Go to: **Customize Form > Client Script**
2. Create new script for your doctype
3. Add custom JavaScript logic

Example for Sales Invoice:

```javascript
frappe.ui.form.on('Sales Invoice', {
    custom_child_customer_selection: function(frm) {
        // Auto-populate Arabic name based on selection
        if (frm.doc.custom_child_customer_selection) {
            // Your custom logic here
        }
    }
});
```

## Support and Resources

- **Documentation**: See `README.md` for detailed field information
- **Excluded Fields**: See `EXCLUDED_FIELDS.md` for information on excluded fields
- **Tests**: Run tests regularly to ensure data integrity
- **Logs**: Check `sites/your-site-name/logs/` for detailed error logs

## Best Practices

1. **Always backup before installation** on production sites
2. **Test in development** environment first
3. **Run tests** after installation to verify functionality
4. **Monitor logs** for any errors or warnings
5. **Keep documentation updated** when adding new fields
6. **Version control** your customizations

## Next Steps

After successful installation:

1. Train users on new custom fields
2. Update any existing data entry processes
3. Configure default values if needed
4. Set up validation rules if required
5. Customize print formats to include new fields
6. Update reports to include custom fields as needed

---

For additional help, refer to the [Frappe Documentation](https://frappeframework.com/docs) or create an issue in the repository.

