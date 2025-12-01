"""
Unit tests for Palconew Custom Fields

This module tests the creation and properties of all custom fields
defined in the Palconew Customization App.
"""

import frappe
import unittest
from palconew_customization_app.install import (
    get_custom_fields,
    get_sales_invoice_fields,
    get_customer_fields,
    get_item_fields,
    get_employee_fields,
    get_payment_entry_fields,
    get_journal_entry_fields,
    get_purchase_invoice_fields,
    get_purchase_receipt_fields,
    get_supplier_fields,
)


class TestCustomFields(unittest.TestCase):
    """Test suite for custom fields"""

    @classmethod
    def setUpClass(cls):
        """Set up test fixtures"""
        # Get all custom fields configuration
        cls.custom_fields_config = get_custom_fields()

    def test_all_doctypes_present(self):
        """Test that all expected doctypes are in the configuration"""
        expected_doctypes = [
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
        
        for doctype in expected_doctypes:
            self.assertIn(
                doctype,
                self.custom_fields_config,
                f"DocType '{doctype}' not found in custom fields configuration"
            )

    def test_sales_invoice_fields_count(self):
        """Test Sales Invoice has correct number of custom fields"""
        fields = get_sales_invoice_fields()
        self.assertEqual(
            len(fields),
            5,
            f"Expected 5 Sales Invoice fields, got {len(fields)}"
        )

    def test_customer_fields_count(self):
        """Test Customer has correct number of custom fields"""
        fields = get_customer_fields()
        self.assertEqual(
            len(fields),
            6,
            f"Expected 6 Customer fields, got {len(fields)}"
        )

    def test_item_fields_count(self):
        """Test Item has correct number of custom fields"""
        fields = get_item_fields()
        self.assertEqual(
            len(fields),
            4,
            f"Expected 4 Item fields, got {len(fields)}"
        )

    def test_employee_fields_count(self):
        """Test Employee has correct number of custom fields"""
        fields = get_employee_fields()
        self.assertEqual(
            len(fields),
            11,
            f"Expected 11 Employee fields, got {len(fields)}"
        )

    def test_payment_entry_fields_count(self):
        """Test Payment Entry has correct number of custom fields"""
        fields = get_payment_entry_fields()
        self.assertEqual(
            len(fields),
            1,
            f"Expected 1 Payment Entry field, got {len(fields)}"
        )

    def test_journal_entry_fields_count(self):
        """Test Journal Entry has correct number of custom fields"""
        fields = get_journal_entry_fields()
        self.assertEqual(
            len(fields),
            1,
            f"Expected 1 Journal Entry field, got {len(fields)}"
        )

    def test_purchase_invoice_fields_count(self):
        """Test Purchase Invoice has correct number of custom fields"""
        fields = get_purchase_invoice_fields()
        self.assertEqual(
            len(fields),
            3,
            f"Expected 3 Purchase Invoice fields, got {len(fields)}"
        )

    def test_purchase_receipt_fields_count(self):
        """Test Purchase Receipt has correct number of custom fields"""
        fields = get_purchase_receipt_fields()
        self.assertEqual(
            len(fields),
            1,
            f"Expected 1 Purchase Receipt field, got {len(fields)}"
        )

    def test_supplier_fields_count(self):
        """Test Supplier has correct number of custom fields"""
        fields = get_supplier_fields()
        self.assertEqual(
            len(fields),
            1,
            f"Expected 1 Supplier field, got {len(fields)}"
        )

    def test_total_custom_fields_count(self):
        """Test total count of custom fields across all doctypes"""
        total = sum(
            len(fields) for fields in self.custom_fields_config.values()
        )
        self.assertEqual(
            total,
            33,
            f"Expected total of 33 custom fields, got {total}"
        )

    def test_all_fields_have_required_properties(self):
        """Test that all custom fields have required properties"""
        required_props = ["fieldname", "label", "fieldtype", "insert_after"]
        
        for doctype, fields in self.custom_fields_config.items():
            for field in fields:
                for prop in required_props:
                    self.assertIn(
                        prop,
                        field,
                        f"Field in {doctype} missing required property: {prop}"
                    )
                    
                # Validate fieldname starts with custom_ (unless it's a break)
                if field["fieldtype"] not in ["Section Break", "Column Break", "Tab Break"]:
                    if not field["fieldname"].startswith("custom_"):
                        # Allow for section/column/tab breaks without custom_ prefix
                        self.fail(
                            f"Field {field['fieldname']} in {doctype} should start with 'custom_'"
                        )

    def test_sales_invoice_specific_fields(self):
        """Test specific Sales Invoice custom fields"""
        fields = {f["fieldname"]: f for f in get_sales_invoice_fields()}
        
        # Test child customer selection field
        self.assertIn("custom_child_customer_selection", fields)
        self.assertEqual(
            fields["custom_child_customer_selection"]["fieldtype"],
            "Select"
        )
        
        # Test arabic child name field
        self.assertIn("custom_arabic_child_name", fields)
        self.assertEqual(
            fields["custom_arabic_child_name"]["fieldtype"],
            "Data"
        )
        self.assertTrue(fields["custom_arabic_child_name"].get("read_only"))
        
        # Test order type field
        self.assertIn("custom_order_type", fields)
        self.assertIn("Dine In", fields["custom_order_type"]["options"])
        
        # Test comments field
        self.assertIn("custom_comments", fields)
        self.assertEqual(fields["custom_comments"]["fieldtype"], "Small Text")

    def test_customer_specific_fields(self):
        """Test specific Customer custom fields"""
        fields = {f["fieldname"]: f for f in get_customer_fields()}
        
        # Test arabic name field
        self.assertIn("custom_arabic_name", fields)
        self.assertTrue(fields["custom_arabic_name"].get("translatable"))
        self.assertTrue(fields["custom_arabic_name"].get("in_global_search"))
        
        # Test customer code field
        self.assertIn("custom_customer_code", fields)
        
        # Test english name field
        self.assertIn("custom_english_name", fields)
        self.assertTrue(fields["custom_english_name"].get("in_list_view"))
        
        # Test child customer fields
        self.assertIn("custom_child_customer", fields)
        self.assertEqual(fields["custom_child_customer"]["fieldtype"], "Tab Break")
        
        self.assertIn("custom_child_customers", fields)
        self.assertEqual(fields["custom_child_customers"]["fieldtype"], "Table")
        self.assertEqual(fields["custom_child_customers"]["options"], "Child Customers")

    def test_item_specific_fields(self):
        """Test specific Item custom fields"""
        fields = {f["fieldname"]: f for f in get_item_fields()}
        
        # Test grade selection field
        self.assertIn("custom_grade_selection", fields)
        self.assertEqual(fields["custom_grade_selection"]["fieldtype"], "Select")
        options = fields["custom_grade_selection"]["options"]
        self.assertIn("A", options)
        self.assertIn("B", options)
        self.assertIn("C", options)
        
        # Test grade tab
        self.assertIn("custom_tab_11", fields)
        self.assertEqual(fields["custom_tab_11"]["fieldtype"], "Tab Break")

    def test_employee_specific_fields(self):
        """Test specific Employee custom fields"""
        fields = {f["fieldname"]: f for f in get_employee_fields()}
        
        # Test arabic name field
        self.assertIn("custom_arabic_name", fields)
        
        # Test civil ID field
        self.assertIn("custom_civil_id", fields)
        
        # Test date fields
        self.assertIn("custom_issue_date", fields)
        self.assertEqual(fields["custom_issue_date"]["fieldtype"], "Date")
        
        self.assertIn("custom_expiry_date", fields)
        self.assertEqual(fields["custom_expiry_date"]["fieldtype"], "Date")
        
        # Test country field has options
        self.assertIn("custom_country", fields)
        self.assertEqual(fields["custom_country"]["fieldtype"], "Select")
        self.assertTrue(len(fields["custom_country"]["options"]) > 100)

    def test_payment_entry_specific_fields(self):
        """Test specific Payment Entry custom fields"""
        fields = {f["fieldname"]: f for f in get_payment_entry_fields()}
        
        # Test beneficiary name field
        self.assertIn("custom_benficiary_name", fields)
        self.assertIn("اسم المستفيد", fields["custom_benficiary_name"]["label"])

    def test_journal_entry_specific_fields(self):
        """Test specific Journal Entry custom fields"""
        fields = {f["fieldname"]: f for f in get_journal_entry_fields()}
        
        # Test reference number field
        self.assertIn("custom_reference_number_copy", fields)
        self.assertTrue(fields["custom_reference_number_copy"].get("no_copy"))
        self.assertIn(
            "depends_on",
            fields["custom_reference_number_copy"]
        )

    def test_purchase_invoice_specific_fields(self):
        """Test specific Purchase Invoice custom fields"""
        fields = {f["fieldname"]: f for f in get_purchase_invoice_fields()}
        
        # Test supplier view name with fetch_from
        self.assertIn("custom_supplier_view_name", fields)
        self.assertTrue(fields["custom_supplier_view_name"].get("read_only"))
        self.assertIn(
            "fetch_from",
            fields["custom_supplier_view_name"]
        )
        
        # Test supplier voucher number
        self.assertIn("custom_supplier_voucher_number", fields)

    def test_purchase_receipt_specific_fields(self):
        """Test specific Purchase Receipt custom fields"""
        fields = {f["fieldname"]: f for f in get_purchase_receipt_fields()}
        
        # Test supplier en name
        self.assertIn("custom_supplier_en_name", fields)
        self.assertTrue(fields["custom_supplier_en_name"].get("read_only"))

    def test_supplier_specific_fields(self):
        """Test specific Supplier custom fields"""
        fields = {f["fieldname"]: f for f in get_supplier_fields()}
        
        # Test supplier cn name
        self.assertIn("custom_supplier_cn_name", fields)
        self.assertTrue(fields["custom_supplier_cn_name"].get("in_global_search"))
        self.assertTrue(fields["custom_supplier_cn_name"].get("bold"))

    def test_no_posa_fields_included(self):
        """Test that POSA (POS Awesome) fields are not included"""
        posa_fields = [
            "posa_return_valid_upto",
            "posa_authorization_code",
            "posa_delivery_date",
            "posa_notes",
            "posa_coupons",
            "posa_offers",
            "posa_referral_company",
            "posa_birthday",
            "posa_discount",
            "posa_batch_price",
        ]
        
        for doctype, fields in self.custom_fields_config.items():
            for field in fields:
                fieldname = field.get("fieldname", "")
                self.assertFalse(
                    any(posa in fieldname for posa in posa_fields),
                    f"POSA field '{fieldname}' found in {doctype} - should be excluded"
                )

    def test_no_system_hr_fields_included(self):
        """Test that system/HR module fields are not included"""
        system_fields = [
            "payroll_cost_center",
            "shift_request_approver",
            "leave_approver",
            "expense_approver",
            "health_insurance_no",
            "default_shift",
            "grade",
            "job_applicant",
            "employment_type",
        ]
        
        for doctype, fields in self.custom_fields_config.items():
            for field in fields:
                fieldname = field.get("fieldname", "")
                self.assertNotIn(
                    fieldname,
                    system_fields,
                    f"System field '{fieldname}' found in {doctype} - should be excluded"
                )

    def test_field_uniqueness_within_doctype(self):
        """Test that field names are unique within each doctype"""
        for doctype, fields in self.custom_fields_config.items():
            fieldnames = [f["fieldname"] for f in fields]
            self.assertEqual(
                len(fieldnames),
                len(set(fieldnames)),
                f"Duplicate fieldnames found in {doctype}"
            )

    def test_translatable_fields_have_proper_type(self):
        """Test that translatable fields have appropriate fieldtypes"""
        valid_translatable_types = [
            "Data", "Small Text", "Text", "Text Editor", "Select"
        ]
        
        for doctype, fields in self.custom_fields_config.items():
            for field in fields:
                if field.get("translatable"):
                    self.assertIn(
                        field["fieldtype"],
                        valid_translatable_types,
                        f"Field {field['fieldname']} in {doctype} is marked translatable "
                        f"but has invalid fieldtype {field['fieldtype']}"
                    )


class TestCustomFieldsInDatabase(unittest.TestCase):
    """
    Test suite for verifying custom fields exist in the database
    Note: These tests require the app to be installed on the site
    """

    def setUp(self):
        """Set up for database tests"""
        self.custom_fields_config = get_custom_fields()

    def test_custom_fields_exist_in_database(self):
        """Test that custom fields are created in the database"""
        for doctype, fields in self.custom_fields_config.items():
            for field_config in fields:
                fieldname = field_config["fieldname"]
                
                # Check if custom field exists
                exists = frappe.db.exists(
                    "Custom Field",
                    {"dt": doctype, "fieldname": fieldname}
                )
                
                self.assertTrue(
                    exists,
                    f"Custom field {fieldname} not found in {doctype}"
                )

    def test_custom_field_properties_in_database(self):
        """Test that custom fields have correct properties in database"""
        for doctype, fields in self.custom_fields_config.items():
            for field_config in fields:
                fieldname = field_config["fieldname"]
                
                # Get custom field from database
                custom_field = frappe.get_doc(
                    "Custom Field",
                    {"dt": doctype, "fieldname": fieldname}
                )
                
                # Verify key properties
                self.assertEqual(
                    custom_field.label,
                    field_config["label"],
                    f"Label mismatch for {doctype}.{fieldname}"
                )
                
                self.assertEqual(
                    custom_field.fieldtype,
                    field_config["fieldtype"],
                    f"Fieldtype mismatch for {doctype}.{fieldname}"
                )

    def test_doctypes_are_valid(self):
        """Test that all doctypes in configuration are valid"""
        for doctype in self.custom_fields_config.keys():
            exists = frappe.db.exists("DocType", doctype)
            self.assertTrue(
                exists,
                f"DocType '{doctype}' does not exist in the system"
            )


class TestUninstallFunctionality(unittest.TestCase):
    """
    Test suite for verifying uninstall functionality
    """

    def test_uninstall_module_exists(self):
        """Test that uninstall module exists"""
        try:
            from palconew_customization_app import uninstall
            self.assertTrue(hasattr(uninstall, 'before_uninstall'))
            self.assertTrue(hasattr(uninstall, 'after_uninstall'))
        except ImportError:
            self.fail("Uninstall module not found")

    def test_uninstall_hooks_configured(self):
        """Test that uninstall hooks are properly configured in hooks.py"""
        from palconew_customization_app import hooks
        
        # Check if hooks are defined (not commented out)
        self.assertTrue(
            hasattr(hooks, 'before_uninstall'),
            "before_uninstall hook not configured in hooks.py"
        )
        self.assertTrue(
            hasattr(hooks, 'after_uninstall'),
            "after_uninstall hook not configured in hooks.py"
        )
        
        # Verify they point to the right functions
        self.assertEqual(
            hooks.before_uninstall,
            "palconew_customization_app.uninstall.before_uninstall"
        )
        self.assertEqual(
            hooks.after_uninstall,
            "palconew_customization_app.uninstall.after_uninstall"
        )

    def test_uninstall_functions_are_callable(self):
        """Test that uninstall functions can be imported and are callable"""
        from palconew_customization_app.uninstall import before_uninstall, after_uninstall
        
        self.assertTrue(callable(before_uninstall))
        self.assertTrue(callable(after_uninstall))


def run_tests():
    """Helper function to run all tests"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestCustomFields))
    suite.addTests(loader.loadTestsFromTestCase(TestCustomFieldsInDatabase))
    suite.addTests(loader.loadTestsFromTestCase(TestUninstallFunctionality))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result


if __name__ == "__main__":
    unittest.main()

