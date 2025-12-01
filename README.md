# Palconew Customization App

Custom fields and customizations for Palconew ERP system.

## Overview

This Frappe application contains custom field definitions for various doctypes used in the Palconew ERP implementation. The app is designed with a clean architecture, organized by doctype, and includes comprehensive tests.

## Features

### Custom Fields by DocType

#### Sales Invoice (5 fields)
- **Child Customer Selection**: Select field for choosing child customers
- **Arabic Child Name**: Display Arabic name of child customer
- **Order Type**: Select order type (Dine In, Drive 2ru, Take Away)
- **Is Bumped**: Checkbox for order status
- **Comments**: Additional comments field

#### Customer (6 fields)
- **Arabic Name**: Arabic name with search and filter support
- **English Name**: English name display
- **Customer Code**: Unique customer code
- **Child Customer Tab**: Dedicated tab for child customer management
- **Add Child Customers Section**: Section for managing child customers
- **Child Customers Table**: Table for child customer records

#### Item (4 fields)
- **Grade Selection**: Select item grade (A/B/C)
- **Grade Tab**: Dedicated tab for grade information
- **Grade Section**: Organizational section
- **Arabic Name**: Arabic item name

#### Employee (11 fields)
- **Arabic Name**: Arabic employee name
- **Designation Arabic**: Arabic designation
- **Designation Based On SA**: Saudi Arabia based designation
- **Designation Based On SA Arabic**: Arabic version
- **Social Affairs Data Section**: Section for SA data
- **Civil ID**: Civil ID number
- **Issue Date**: ID issue date
- **Expiry Date**: ID expiry date
- **Residence Number**: Residence number
- **Country**: Country selection (in Arabic)

#### Purchase Invoice (3 fields)
- **Supplier View Name**: Fetched from supplier
- **Supplier Voucher Number**: External voucher reference
- **Fetch Supplier Info Button**: HTML button field

#### Purchase Receipt (1 field)
- **Supplier EN Name**: English supplier name

#### Supplier (1 field)
- **Supplier CN Name**: Chinese/Custom supplier name with search support

#### Payment Entry (1 field)
- **Beneficiary Name**: Bilingual beneficiary name (English/Arabic)

#### Journal Entry (1 field)
- **Reference Number**: Bank entry reference number

## Installation

### Prerequisites
- Frappe Framework (v14 or higher recommended)
- bench CLI tool

### Steps

1. **Get the app**
```bash
cd /path/to/frappe-bench
bench get-app /path/to/palconew_customization_app
```

2. **Install on your site**
```bash
bench --site your-site-name install-app palconew_customization_app
```

3. **Migrate**
```bash
bench --site your-site-name migrate
```

The custom fields will be automatically created after installation.

## Architecture

The app follows a clean, modular architecture:

```
palconew_customization_app/
├── palconew_customization_app/
│   ├── __init__.py              # App version
│   ├── hooks.py                  # Frappe hooks and fixtures
│   ├── install.py                # Installation and field creation logic
│   ├── fixtures/                 # Future: Additional fixtures
│   ├── tests/                    # Unit tests
│   │   ├── __init__.py
│   │   └── test_custom_fields.py
│   └── public/                   # Future: JS/CSS assets
├── setup.py                      # Python package setup
├── requirements.txt              # Dependencies
├── MANIFEST.in                   # Package manifest
├── .gitignore                    # Git ignore rules
└── README.md                     # This file
```

### Design Principles

1. **Separation of Concerns**: Each doctype's fields are defined in separate functions
2. **Maintainability**: Clear, self-documenting code with docstrings
3. **Testability**: Comprehensive unit tests for all custom fields
4. **Fixtures**: Uses Frappe's fixture system for version control
5. **Idempotency**: Safe to run installation multiple times

## Excluded Fields

The following fields from the exported configuration were **intentionally excluded** as they belong to other apps:

### POSA (POS Awesome) Fields - 39 fields
These fields are managed by the POS Awesome app and should not be included in this custom app:
- Sales Invoice: posa_return_valid_upto, posa_authorization_code, posa_delivery_date, posa_notes, posa_coupons, posa_offers, etc.
- Sales Order: posa_coupons, posa_offers, posa_notes
- Customer: posa_referral_company, posa_referral_code, posa_birthday, posa_discount
- Company: posa_referral_campaign, posa_primary_offer, posa_customer_offer
- Address: posa_delivery_charges
- Batch: posa_batch_price
- Item Barcode: posa_uom

### System/HR Module Fields - 40 fields
These fields are system-generated or part of standard Frappe HR module:
- Employee: payroll_cost_center, shift_request_approver, leave_approver, expense_approver, health_insurance_no, health_insurance_provider, default_shift, grade, job_applicant, employment_type
- Department: expense_approvers, leave_approvers, shift_request_approver, leave_block_list, payroll_cost_center
- Company: default_payroll_payable_account, default_employee_advance_account, default_expense_claim_payable_account
- Communication: company
- Email Account: company
- Terms and Conditions: hr
- Timesheet: salary_slip
- Task: total_expense_claim
- Project: total_expense_claim
- Designation: skills, appraisal_template
- Print Settings: print_taxes_with_zero_amount, print_uom_after_quantity, compact_item_print

## Testing

Run the test suite:

```bash
# Run all tests for the app
bench --site your-site-name run-tests --app palconew_customization_app

# Run specific test
bench --site your-site-name run-tests --app palconew_customization_app --module palconew_customization_app.tests.test_custom_fields
```

### Test Coverage

The test suite includes **31 comprehensive tests** that validate:

#### Configuration Tests
- ✅ All 9 doctypes are present in configuration
- ✅ Correct field counts per doctype (33 total fields)
- ✅ All fields have required properties
- ✅ Field naming conventions (custom_ prefix)
- ✅ Field uniqueness within each doctype

#### Field Property Tests
- ✅ Fieldtype correctness for all fields
- ✅ Label accuracy and translations
- ✅ Read-only flags on auto-populated fields
- ✅ Fetch_from configurations
- ✅ Translatable field types

#### Exclusion Tests
- ✅ No POSA (POS Awesome) fields included
- ✅ No system/HR module fields included

#### Database Tests
- ✅ Custom fields exist in database after installation
- ✅ Field properties match configuration
- ✅ All referenced doctypes are valid

#### Uninstall Tests
- ✅ Uninstall module exists and is importable
- ✅ Uninstall hooks are properly configured
- ✅ Uninstall functions are callable

## Maintenance

### Adding New Custom Fields

1. Add field definition in `install.py`:
```python
def get_your_doctype_fields():
    return [
        {
            "fieldname": "custom_your_field",
            "label": "Your Field Label",
            "fieldtype": "Data",
            "insert_after": "existing_field"
        }
    ]
```

2. Add doctype to `get_custom_fields()`:
```python
def get_custom_fields():
    return {
        # ... existing doctypes
        "Your DocType": get_your_doctype_fields(),
    }
```

3. Add to fixtures in `hooks.py`:
```python
"Your DocType-custom_your_field",
```

4. Add test case in `test_custom_fields.py`

5. Run migrate:
```bash
bench --site your-site-name migrate
```

### Updating Existing Fields

Simply modify the field definition in `install.py` and run:
```bash
bench --site your-site-name migrate
```

The `create_custom_fields()` function uses `update=True` to safely update existing fields.

## Uninstallation

To uninstall the app:

```bash
bench --site your-site-name uninstall-app palconew_customization_app
```

### Automatic Cleanup

The app includes **automatic cleanup** functionality that removes all custom fields during uninstallation:

✅ **All 33 custom fields are automatically deleted**  
✅ **No manual cleanup required**  
✅ **Clean uninstall with no orphaned data**

The uninstall process will:
1. Remove all custom fields from the 9 doctypes
2. Clear cache to reflect changes
3. Log all cleanup actions
4. Show confirmation message

### Manual Cleanup (If Needed)

If for any reason automatic cleanup fails, you can manually remove custom fields:

```python
import frappe

# Delete all custom fields created by this app
doctypes = ["Sales Invoice", "Customer", "Item", "Employee", 
            "Payment Entry", "Journal Entry", "Purchase Invoice", 
            "Purchase Receipt", "Supplier"]

for dt in doctypes:
    custom_fields = frappe.get_all(
        "Custom Field",
        filters={"dt": dt, "fieldname": ["like", "custom_%"]},
        pluck="name"
    )
    for cf in custom_fields:
        frappe.delete_doc("Custom Field", cf, force=True)

frappe.db.commit()
```

## Support

For issues or questions, please contact the development team or create an issue in the repository.

## License

MIT License

## Version History

### v0.0.1 (Current Release)
- ✅ Initial implementation with 33 custom fields across 9 doctypes
- ✅ Comprehensive test suite (31 tests, all passing)
- ✅ Full documentation
- ✅ Clean architecture with modular design
- ✅ Automatic uninstall cleanup functionality
- ✅ Child Customers doctype for customer hierarchy
- ✅ Multilingual support (English/Arabic)

