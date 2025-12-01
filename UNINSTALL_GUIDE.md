# Uninstall Guide

## Overview

The Palconew Customization App includes **automatic cleanup** functionality that ensures all custom fields are properly removed when the app is uninstalled.

## Automatic Cleanup Process

When you uninstall the app, the following happens automatically:

### Step 1: Before Uninstall Hook
The `before_uninstall()` function runs and:
1. Identifies all custom fields in the 9 doctypes
2. Deletes each custom field from the database
3. Logs all cleanup actions
4. Shows progress and summary

### Step 2: After Uninstall Hook
The `after_uninstall()` function runs and:
1. Clears cache to ensure UI reflects changes
2. Shows confirmation message
3. Logs completion

## Uninstall Command

```bash
bench --site your-site-name uninstall-app palconew_customization_app
```

## What Gets Removed

### Custom Fields (33 total)
All custom fields across these doctypes are automatically deleted:

| DocType | Fields Removed |
|---------|----------------|
| Sales Invoice | 5 fields |
| Customer | 6 fields |
| Item | 4 fields |
| Employee | 11 fields |
| Payment Entry | 1 field |
| Journal Entry | 1 field |
| Purchase Invoice | 3 fields |
| Purchase Receipt | 1 field |
| Supplier | 1 field |

### Custom DocTypes
- **Child Customers** doctype is removed (standard Frappe behavior)

### What Stays
- **Data in standard fields** remains intact
- **Documents** (Sales Invoices, Customers, etc.) are not affected
- **Other apps** and their customizations are not affected

## Verification

After uninstallation, you can verify cleanup:

```bash
# Check if custom fields are removed
bench --site your-site-name console
```

```python
import frappe

# Should return 0 for all doctypes
doctypes = ["Sales Invoice", "Customer", "Item", "Employee", 
            "Payment Entry", "Journal Entry", "Purchase Invoice", 
            "Purchase Receipt", "Supplier"]

for dt in doctypes:
    count = frappe.db.count("Custom Field", {
        "dt": dt, 
        "fieldname": ["like", "custom_%"]
    })
    print(f"{dt}: {count} custom fields remaining")
```

## Manual Cleanup (Fallback)

If automatic cleanup fails for any reason, you can manually remove custom fields:

### Method 1: Using Frappe Console

```bash
bench --site your-site-name console
```

```python
import frappe

# Delete all custom fields
doctypes = ["Sales Invoice", "Customer", "Item", "Employee", 
            "Payment Entry", "Journal Entry", "Purchase Invoice", 
            "Purchase Receipt", "Supplier"]

removed = 0
for dt in doctypes:
    custom_fields = frappe.get_all(
        "Custom Field",
        filters={"dt": dt, "fieldname": ["like", "custom_%"]},
        pluck="name"
    )
    
    for cf in custom_fields:
        frappe.delete_doc("Custom Field", cf, force=True)
        removed += 1
        print(f"Deleted: {cf}")

frappe.db.commit()
print(f"\nTotal removed: {removed} custom fields")
```

### Method 2: Using Desk UI

1. Go to **Customize Form**
2. Select each DocType
3. Find custom fields (starting with `custom_`)
4. Click the field and select **Delete**
5. Save the form

### Method 3: Direct SQL (Advanced)

```bash
bench --site your-site-name console
```

```python
import frappe

# WARNING: This permanently deletes data
frappe.db.sql("""
    DELETE FROM `tabCustom Field` 
    WHERE fieldname LIKE 'custom_%' 
    AND dt IN (
        'Sales Invoice', 'Customer', 'Item', 'Employee', 
        'Payment Entry', 'Journal Entry', 'Purchase Invoice', 
        'Purchase Receipt', 'Supplier'
    )
""")

frappe.db.commit()
print("All custom fields removed via SQL")
```

## Troubleshooting

### Issue: "Permission denied" during uninstall

**Solution:**
```bash
# Run as Administrator or with sudo
sudo bench --site your-site-name uninstall-app palconew_customization_app
```

### Issue: Custom fields still visible after uninstall

**Solution:**
```bash
# Clear cache and restart
bench --site your-site-name clear-cache
bench restart
```

### Issue: Uninstall hook not running

**Cause:** Hooks might be commented out in `hooks.py`

**Solution:** Ensure these lines are uncommented in `hooks.py`:
```python
before_uninstall = "palconew_customization_app.uninstall.before_uninstall"
after_uninstall = "palconew_customization_app.uninstall.after_uninstall"
```

### Issue: Error during custom field deletion

**Solution:** Use force delete:
```python
frappe.delete_doc("Custom Field", field_name, force=True, ignore_permissions=True)
```

## Reinstallation

If you need to reinstall the app after uninstalling:

```bash
# Install the app again
bench --site your-site-name install-app palconew_customization_app

# Migrate to create custom fields
bench --site your-site-name migrate

# Restart
bench restart
```

All 33 custom fields will be recreated automatically.

## Best Practices

### Before Uninstalling

1. **Backup your site:**
   ```bash
   bench --site your-site-name backup
   ```

2. **Export important data** that uses custom fields

3. **Notify users** that custom fields will be removed

4. **Test in development** before production uninstall

### After Uninstalling

1. **Verify cleanup** using the verification script above
2. **Clear browser cache** to remove any cached forms
3. **Test critical workflows** to ensure they still work
4. **Check for any dependent customizations**

## Safety Features

The uninstall process includes several safety features:

✅ **Error handling** - Continues even if some fields fail to delete  
✅ **Logging** - All actions are logged for audit trail  
✅ **Confirmation messages** - Shows what was removed  
✅ **Force delete** - Uses `force=True` to handle locked fields  
✅ **Transaction commit** - Ensures changes are persisted  

## Support

If you encounter issues during uninstallation:

1. Check the Frappe logs: `bench --site your-site-name logs`
2. Review the error messages in the console
3. Try manual cleanup methods above
4. Contact support with error details

## Technical Details

### Uninstall Hook Location
- File: `palconew_customization_app/uninstall.py`
- Functions: `before_uninstall()`, `after_uninstall()`

### Hook Configuration
- File: `palconew_customization_app/hooks.py`
- Lines: 73-74

### Test Coverage
- File: `palconew_customization_app/tests/test_custom_fields.py`
- Class: `TestUninstallFunctionality`
- Tests: 3 tests covering uninstall functionality

---

**Last Updated:** December 2025  
**App Version:** v0.0.1

