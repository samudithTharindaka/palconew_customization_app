import frappe


def before_uninstall():
    """
    Called before app uninstall to clean up custom fields
    This ensures all custom fields created by this app are removed
    """
    frappe.logger().info("Starting Palconew custom fields removal...")
    
    # Get all doctypes that have custom fields from this app
    doctypes = [
        "Sales Invoice",
        "Customer",
        "Item",
        "Employee",
        "Payment Entry",
        "Journal Entry",
        "Purchase Invoice",
        "Purchase Receipt",
        "Supplier"
    ]
    
    removed_count = 0
    error_count = 0
    
    for doctype in doctypes:
        try:
            # Get all custom fields for this doctype that start with custom_
            custom_fields = frappe.get_all(
                "Custom Field",
                filters={
                    "dt": doctype,
                    "fieldname": ["like", "custom_%"]
                },
                pluck="name"
            )
            
            # Delete each custom field
            for cf in custom_fields:
                try:
                    frappe.delete_doc("Custom Field", cf, force=True)
                    frappe.logger().info(f"Deleted custom field: {cf}")
                    removed_count += 1
                except Exception as e:
                    frappe.logger().error(f"Error deleting custom field {cf}: {str(e)}")
                    error_count += 1
            
            if custom_fields:
                frappe.logger().info(f"Removed {len(custom_fields)} custom fields from {doctype}")
        
        except Exception as e:
            frappe.logger().error(f"Error processing {doctype}: {str(e)}")
            error_count += 1
    
    # Commit the changes
    frappe.db.commit()
    
    # Log summary
    frappe.logger().info(f"Custom fields removal complete: {removed_count} removed, {error_count} errors")
    
    if removed_count > 0:
        frappe.msgprint(
            f"Successfully removed {removed_count} custom fields",
            title="Cleanup Complete",
            indicator="green"
        )


def after_uninstall():
    """
    Called after app uninstall for additional cleanup and logging
    """
    frappe.logger().info("Palconew Customization App uninstalled successfully")
    
    # Clear cache to ensure UI reflects changes
    frappe.clear_cache()
    
    frappe.msgprint(
        "Palconew Customization App has been uninstalled. All custom fields have been removed.",
        title="Uninstall Complete",
        indicator="blue"
    )

