# Architecture Documentation

## App Structure

```
palconew_customization_app/
│
├── Core Configuration Files
│   ├── setup.py                      # Python package configuration
│   ├── requirements.txt              # Dependencies (frappe)
│   ├── pyproject.toml               # Modern Python project config
│   ├── MANIFEST.in                  # Package manifest for distribution
│   ├── .gitignore                   # Git ignore patterns
│   └── LICENSE                      # MIT License
│
├── Documentation (1,500+ lines)
│   ├── README.md                    # Main documentation (320 lines)
│   ├── INSTALLATION_GUIDE.md        # Installation & troubleshooting (420 lines)
│   ├── EXCLUDED_FIELDS.md           # Excluded fields rationale (430 lines)
│   ├── PROJECT_SUMMARY.md           # Project overview (280 lines)
│   ├── QUICK_START.md               # Quick start guide (150 lines)
│   └── ARCHITECTURE.md              # This file
│
└── palconew_customization_app/      # Main Python package
    ├── __init__.py                  # Version: 0.0.1
    ├── hooks.py                     # Frappe hooks & fixtures (274 lines)
    ├── install.py                   # Installation logic (393 lines)
    │
    ├── fixtures/                    # Future: JSON fixtures
    │   └── .gitkeep
    │
    ├── tests/                       # Test suite
    │   ├── __init__.py
    │   └── test_custom_fields.py   # 30+ tests (600+ lines)
    │
    └── public/                      # Future: Static assets
        └── .gitkeep
```

## Component Architecture

### 1. Hooks System (`hooks.py`)

**Purpose**: Frappe integration point

```
┌─────────────────────────────────────────┐
│         Frappe Framework                │
└────────────────┬────────────────────────┘
                 │
                 ↓
         ┌───────────────┐
         │   hooks.py    │
         └───────┬───────┘
                 │
         ┌───────┴────────┬─────────────┐
         ↓                ↓             ↓
    after_sync      fixtures    app_metadata
         │                │             │
         ↓                ↓             ↓
    install.py    field_names    name,version,etc
```

**Key Components**:
- `app_name`, `app_title`, `app_description`: App metadata
- `after_sync`: Hook that triggers after migration
- `fixtures`: List of custom field names for export/import

### 2. Installation System (`install.py`)

**Purpose**: Custom field creation and management

```
┌──────────────────────────────────────────────────┐
│              after_sync() Hook                   │
└─────────────────────┬────────────────────────────┘
                      │
                      ↓
        ┌─────────────────────────────┐
        │ create_palconew_custom_      │
        │        _fields()             │
        └──────────────┬───────────────┘
                       │
                       ↓
           ┌───────────────────────┐
           │  get_custom_fields()  │
           └───────┬───────────────┘
                   │
    ┌──────────────┼──────────────┬─────────────────┐
    ↓              ↓              ↓                 ↓
get_sales_    get_customer_  get_item_    get_employee_
invoice_()      _fields()     _fields()     _fields()
    │              │              │                 │
    └──────────────┴──────────────┴─────────────────┘
                       │
                       ↓
         ┌─────────────────────────────┐
         │ frappe.create_custom_fields()│
         └──────────────┬───────────────┘
                        │
                        ↓
              ┌──────────────────┐
              │ Database Update  │
              └──────────────────┘
```

**Function Hierarchy**:
```
after_sync()
└── create_palconew_custom_fields()
    └── get_custom_fields()
        ├── get_sales_invoice_fields()
        ├── get_customer_fields()
        ├── get_item_fields()
        ├── get_employee_fields()
        ├── get_payment_entry_fields()
        ├── get_journal_entry_fields()
        ├── get_purchase_invoice_fields()
        ├── get_purchase_receipt_fields()
        └── get_supplier_fields()
```

### 3. Custom Field Definition Pattern

Each doctype has a dedicated function returning field configurations:

```python
def get_<doctype>_fields():
    """Custom fields for <DocType> DocType"""
    return [
        {
            "fieldname": "custom_field_name",    # Required: unique identifier
            "label": "Field Label",              # Required: display name
            "fieldtype": "Data",                 # Required: field type
            "insert_after": "existing_field",    # Required: position
            "in_standard_filter": 1,             # Optional: searchable
            "in_list_view": 1,                   # Optional: show in list
            "translatable": 1,                   # Optional: multilingual
            "read_only": 1,                      # Optional: not editable
            # ... more optional properties
        }
    ]
```

### 4. Test Architecture

```
test_custom_fields.py
│
├── TestCustomFields (Configuration Tests)
│   ├── test_all_doctypes_present()
│   ├── test_<doctype>_fields_count() × 9
│   ├── test_total_custom_fields_count()
│   ├── test_all_fields_have_required_properties()
│   ├── test_<doctype>_specific_fields() × 9
│   ├── test_no_posa_fields_included()
│   ├── test_no_system_hr_fields_included()
│   ├── test_field_uniqueness_within_doctype()
│   └── test_translatable_fields_have_proper_type()
│
└── TestCustomFieldsInDatabase (Integration Tests)
    ├── test_custom_fields_exist_in_database()
    ├── test_custom_field_properties_in_database()
    └── test_doctypes_are_valid()
```

## Data Flow

### Installation Flow

```
User: bench migrate
    ↓
Frappe: Runs database migrations
    ↓
Frappe: Triggers after_sync hook
    ↓
hooks.py: Calls install.after_sync()
    ↓
install.py: create_palconew_custom_fields()
    ↓
install.py: get_custom_fields() → Returns dict of all fields
    ↓
Frappe: create_custom_fields(fields, update=True)
    ↓
Database: Creates/Updates Custom Field records
    ↓
Frappe: Updates DocType schemas
    ↓
User: Custom fields now available in forms
```

### Field Access Flow

```
User opens form (e.g., Sales Invoice)
    ↓
Frappe: Loads DocType metadata
    ↓
Frappe: Queries Custom Field table
    ↓
Frappe: Merges custom fields with standard fields
    ↓
Frappe: Renders form with all fields
    ↓
User: Sees custom fields in the form
```

## Design Patterns

### 1. Factory Pattern
Each `get_<doctype>_fields()` function acts as a factory for field configurations.

### 2. Registry Pattern
`get_custom_fields()` acts as a registry of all custom field factories.

### 3. Hook Pattern
Frappe's `after_sync` hook allows integration without modifying core.

### 4. Configuration as Code
All fields defined in Python, version-controlled, testable.

## Field Property Reference

### Required Properties
- `fieldname`: Unique identifier (must start with `custom_`)
- `label`: Display name for the field
- `fieldtype`: Type of field (Data, Select, Date, etc.)
- `insert_after`: Position relative to existing field

### Common Optional Properties
- `in_standard_filter`: Add to standard filters (0/1)
- `in_list_view`: Show in list view (0/1)
- `in_global_search`: Include in global search (0/1)
- `translatable`: Allow translation (0/1)
- `read_only`: Make field read-only (0/1)
- `bold`: Bold in list view (0/1)
- `no_copy`: Don't copy when duplicating (0/1)
- `depends_on`: Show field conditionally
- `mandatory_depends_on`: Make mandatory conditionally
- `fetch_from`: Auto-fetch from linked doc
- `fetch_on_save_if_empty`: Fetch only if empty
- `options`: Options for Select/Link fields
- `default`: Default value

### Layout Properties
- `fieldtype: "Section Break"`: Start new section
- `fieldtype: "Column Break"`: Start new column
- `fieldtype: "Tab Break"`: Start new tab

## Scalability Considerations

### Adding New DocTypes

1. Create new function in `install.py`:
```python
def get_new_doctype_fields():
    return [...]
```

2. Add to registry in `get_custom_fields()`:
```python
def get_custom_fields():
    return {
        # ... existing doctypes
        "New DocType": get_new_doctype_fields(),
    }
```

3. Add to fixtures in `hooks.py`:
```python
"New DocType-custom_field_name",
```

4. Add tests in `test_custom_fields.py`:
```python
def test_new_doctype_fields_count(self):
    ...
```

### Performance Optimization

- Fields loaded only when form is opened
- Minimal database queries (batch operations)
- Cached after first load
- No runtime overhead during transactions

### Security

- All fields follow Frappe's permission system
- Read/Write controlled by role permissions
- No SQL injection risk (uses ORM)
- Validated through Frappe's field validation

## Integration Points

### With Frappe
- Uses standard Custom Field DocType
- Follows Frappe naming conventions
- Integrates with Customize Form tool
- Compatible with Frappe fixtures

### With ERPNext
- Extends core doctypes (Sales Invoice, Customer, etc.)
- Compatible with standard workflows
- Works with reports and print formats
- Maintains data integrity

### With Other Apps
- Isolated field namespace (`custom_` prefix)
- No conflicts with POSA or HR apps
- Can coexist with multiple custom apps
- Clean uninstallation possible

## Testing Strategy

### Unit Tests (70%)
- Field configuration validation
- Property correctness
- Count verification
- Exclusion validation

### Integration Tests (30%)
- Database field creation
- Property persistence
- DocType validity

### Test Coverage
- 30+ test cases
- All 33 fields covered
- All 9 doctypes covered
- Negative tests for exclusions

## Deployment Architecture

```
Development Environment
    ↓
    │ git commit & push
    ↓
Version Control (Git)
    ↓
    │ git pull or deploy script
    ↓
Production Server
    ↓
    │ bench get-app
    ↓
Frappe Bench
    ↓
    │ bench install-app
    ↓
Site(s)
    ↓
    │ bench migrate
    ↓
Custom Fields Active
```

## Maintenance Workflow

### Regular Maintenance
1. Update field definitions in `install.py`
2. Update tests in `test_custom_fields.py`
3. Update fixtures in `hooks.py`
4. Run tests locally
5. Commit changes
6. Deploy to production
7. Run `bench migrate`
8. Clear cache
9. Verify in UI

### Emergency Fixes
1. Identify issue
2. Fix in `install.py`
3. Test locally
4. Deploy immediately
5. Run `bench migrate`
6. Monitor logs

## File Size Reference

| File | Lines | Purpose | Complexity |
|------|-------|---------|------------|
| install.py | 393 | High | Field definitions |
| hooks.py | 274 | Low | Configuration |
| test_custom_fields.py | 600+ | Medium | Testing |
| README.md | 320 | - | Documentation |
| INSTALLATION_GUIDE.md | 420 | - | Documentation |
| EXCLUDED_FIELDS.md | 430 | - | Documentation |

**Total Code**: ~1,300 lines
**Total Docs**: ~1,500 lines
**Test Coverage**: 30+ tests

## Dependencies

```
palconew_customization_app
    └── frappe (framework)
        ├── Database layer (MariaDB/PostgreSQL)
        ├── Web framework (Werkzeug)
        ├── Template engine (Jinja2)
        └── ORM layer
```

## Future Enhancements

### Phase 2 (Optional)
- Client-side scripts for field interactions
- Custom validations
- Field-level permissions
- Default value logic

### Phase 3 (Optional)
- Custom reports using new fields
- Print format customizations
- API endpoints
- Webhooks

## Conclusion

The architecture follows these principles:

1. **Modularity**: Each doctype isolated
2. **Maintainability**: Clear code structure
3. **Testability**: Comprehensive tests
4. **Scalability**: Easy to extend
5. **Documentation**: Well-documented
6. **Best Practices**: Follows Frappe conventions

---

**Architecture Version**: 1.0
**Last Updated**: 2025-11-26
**Status**: Production Ready ✅

