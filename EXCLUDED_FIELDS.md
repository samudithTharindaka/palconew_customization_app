# Excluded Fields Documentation

This document lists all fields that were present in the exported `custom_attributes.csv` but were **intentionally excluded** from the Palconew Customization App because they belong to other apps or are system-generated.

## Summary

- **Total fields in export**: 112
- **Custom fields included**: 33 (29.5%)
- **POSA fields excluded**: 39 (34.8%)
- **System/HR fields excluded**: 40 (35.7%)

## 1. POSA (POS Awesome) Fields - 39 fields

These fields are managed by the **POS Awesome** app and should remain with that app's installation.

### Sales Invoice (13 fields)
| Fieldname | Label | Notes |
|-----------|-------|-------|
| `posa_return_valid_upto` | Return Valid Upto | POS return functionality |
| `posa_authorization_code` | Authorization Code | POS payment authorization |
| `posa_delivery_date` | Delivery Date | POS delivery tracking |
| `posa_column_break_111` | - | Layout field |
| `posa_notes` | Additional Notes | POS notes |
| `posa_additional_notes_section` | Additional Notes | Section break |
| `posa_coupons` | POS Coupons Detail | Table field |
| `posa_offers` | POS Offers Detail | Table field |
| `posa_delivery_charges_rate` | Delivery Charges Rate | POS delivery |
| `posa_delivery_charges` | Delivery Charges | Link to delivery charges |
| `posa_is_printed` | Printed | Print tracking |
| `posa_pos_opening_shift` | POS Shift | Shift management |

### Sales Invoice Item (4 fields)
| Fieldname | Label | Notes |
|-----------|-------|-------|
| `posa_is_replace` | Is Offer Replace For item Row ID | Offer management |
| `posa_is_offer` | Is Offer | Offer tracking |
| `posa_offer_applied` | Offer Applied | Offer status |
| `posa_offers` | POS Offers | Offers text |
| `posa_delivery_date` | Delivery Date | Item delivery |
| `posa_row_id` | Row ID | Row identification |
| `posa_notes` | Additional Notes | Item notes |

### Sales Order (2 fields)
| Fieldname | Label | Notes |
|-----------|-------|-------|
| `posa_coupons` | POS Coupons Detail | Table field |
| `posa_offers` | POS Offers Detail | Table field |
| `posa_notes` | Additional Notes | Order notes |

### Sales Order Item (2 fields)
| Fieldname | Label | Notes |
|-----------|-------|-------|
| `posa_row_id` | Row ID | Row identification |
| `posa_notes` | Additional Notes | Item notes |

### Customer (4 fields)
| Fieldname | Label | Notes |
|-----------|-------|-------|
| `posa_referral_company` | Referral Company | Referral program |
| `posa_referral_code` | Referral Code | Referral tracking |
| `posa_referral_section` | Referral Code | Section break |
| `posa_birthday` | Birthday | Customer birthday |
| `posa_discount` | Discount % | Customer discount |

### Company (5 fields)
| Fieldname | Label | Notes |
|-----------|-------|-------|
| `posa_referral_campaign` | Referral Campaign | Campaign link |
| `posa_primary_offer` | Primary Customer Offer | Offer management |
| `posa_customer_offer` | Final Customer Offer | Offer management |
| `posa_column_break_22` | - | Layout field |
| `posa_auto_referral` | Auto Create Referral For New Customers | Automation |
| `posa_referral_section` | Referral Code | Section break |

### Other POSA Fields (4 fields)
| DocType | Fieldname | Label | Notes |
|---------|-----------|-------|-------|
| Sales Invoice Reference | `pos_invoice` | POS Invoice | Link field |
| Sales Invoice Item | `name_overridden` | Name Overridden | Name tracking |
| Address | `posa_delivery_charges` | Delivery Charges | Link field |
| Batch | `posa_batch_price` | Price | Batch pricing |
| Item Barcode | `posa_uom` | UOM | UOM tracking |

## 2. System/HR Module Fields - 40 fields

These fields are either system-generated (Is System Generated = 1) or part of the standard Frappe HR module.

### Employee (15 fields)
| Fieldname | Label | Module/Source |
|-----------|-------|---------------|
| `payroll_cost_center` | Payroll Cost Center | HR Module |
| `salary_cb` | - | HR Module (Column Break) |
| `shift_request_approver` | Shift Request Approver | HR Module |
| `column_break_45` | - | HR Module (Column Break) |
| `leave_approver` | Leave Approver | HR Module |
| `expense_approver` | Expense Approver | HR Module |
| `approvers_section` | Approvers | HR Module |
| `health_insurance_no` | Health Insurance No | HR Module |
| `health_insurance_provider` | Health Insurance Provider | HR Module |
| `health_insurance_section` | Health Insurance | HR Module |
| `default_shift` | Default Shift | HR Module |
| `grade` | Grade | HR Module |
| `job_applicant` | Job Applicant | HR Module |
| `employment_type` | Employment Type | HR Module |

**Reason**: These are standard HR module fields that come with Frappe/ERPNext HR functionality.

### Department (6 fields)
| Fieldname | Label | Module/Source |
|-----------|-------|---------------|
| `expense_approvers` | Expense Approver | HR Module |
| `leave_approvers` | Leave Approver | HR Module |
| `shift_request_approver` | Shift Request Approver | HR Module |
| `approvers` | Approvers | HR Module |
| `leave_block_list` | Leave Block List | HR Module |
| `column_break_9` | - | HR Module (Column Break) |
| `payroll_cost_center` | Payroll Cost Center | HR Module |
| `section_break_4` | - | HR Module (Section Break) |

**Reason**: Department approval and payroll settings from HR module.

### Company (6 fields)
| Fieldname | Label | Module/Source |
|-----------|-------|---------------|
| `default_payroll_payable_account` | Default Payroll Payable Account | HR Module |
| `column_break_10` | - | HR Module (Column Break) |
| `default_employee_advance_account` | Default Employee Advance Account | HR Module |
| `default_expense_claim_payable_account` | Default Expense Claim Payable Account | HR Module |
| `hr_settings_section` | HR & Payroll Settings | HR Module |
| `hr_and_payroll_tab` | HR & Payroll | HR Module (Tab) |

**Reason**: Company-level HR and payroll account configurations.

### Designation (3 fields)
| Fieldname | Label | Module/Source |
|-----------|-------|---------------|
| `skills` | Skills | HR Module |
| `required_skills_section` | Required Skills | HR Module |
| `appraisal_template` | Appraisal Template | HR Module |

**Reason**: Designation skills and appraisal functionality from HR module.

### Print Settings (3 fields)
| Fieldname | Label | Module/Source |
|-----------|-------|---------------|
| `print_taxes_with_zero_amount` | Print taxes with zero amount | System Generated |
| `print_uom_after_quantity` | Print UOM after Quantity | System Generated |
| `compact_item_print` | Compact Item Print | System Generated |

**Reason**: System-level print settings that are standard configuration.

### Communication & Email (2 fields)
| DocType | Fieldname | Label | Module/Source |
|---------|-----------|-------|---------------|
| Communication | `company` | Company | System Generated |
| Email Account | `company` | Company | System Generated |

**Reason**: System-generated fields for linking communications to companies.

### Other System Fields (5 fields)
| DocType | Fieldname | Label | Module/Source |
|---------|-----------|-------|---------------|
| Terms and Conditions | `hr` | HR | HR Module |
| Timesheet | `salary_slip` | Salary Slip | HR Module |
| Task | `total_expense_claim` | Total Expense Claim (via Expense Claim) | HR Module |
| Project | `total_expense_claim` | Total Expense Claim (via Expense Claims) | HR Module |
| Address | `is_your_company_address` | Is Your Company Address | System/Standard |
| Contact | `is_billing_contact` | Is Billing Contact | System/Standard |
| Address | `tax_category` | Tax Category | System/Standard |

**Reason**: These are standard fields from various system modules or generated by other apps.

## Guidelines for Future Maintenance

### When Adding New Fields

1. **Check the prefix**: 
   - If it starts with `custom_`, it's likely a custom field → **INCLUDE**
   - If it starts with `posa_`, it's from POS Awesome → **EXCLUDE**
   - If it has no prefix and "Is System Generated" = 1 → **EXCLUDE**

2. **Check the module**:
   - If "Module (for export)" is empty and it's not `custom_*` → likely system field → **EXCLUDE**
   - If it's clearly from HR, Accounts, or other standard modules → **EXCLUDE**

3. **Check the DocType**:
   - If the DocType is from another app (e.g., POS Coupon Detail) → **EXCLUDE**

4. **When in doubt**:
   - Check if the field exists in a fresh Frappe/ERPNext installation
   - If yes → **EXCLUDE** (it's standard)
   - If no and not from another app → **INCLUDE**

### Maintaining Field Integrity

- Always export custom fields from the Build page, not from database dumps
- Document any new excluded fields in this file
- Update the count summaries when adding or removing fields
- Keep excluded field lists organized by app/module for clarity

## Version History

### v0.0.1 (Initial Release)
- Initial categorization of 112 exported fields
- 33 custom fields included
- 39 POSA fields documented and excluded
- 40 system/HR fields documented and excluded

