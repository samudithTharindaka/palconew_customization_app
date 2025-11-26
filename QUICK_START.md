# Quick Start Guide - Palconew Customization App

## One-Time Installation

Run these commands in sequence:

```bash
# Navigate to your bench directory
cd /home/samudith/frappe-bench

# Install the app
bench get-app apps/palconew_customization_app

# Install on your site (replace 'your-site-name' with actual site name)
bench --site your-site-name install-app palconew_customization_app

# Run migration to create custom fields
bench --site your-site-name migrate

# Clear cache
bench --site your-site-name clear-cache

# Restart bench
bench restart
```

## Verify Installation

```bash
# Check app is installed
bench --site your-site-name list-apps

# Run tests to verify everything works
bench --site your-site-name run-tests --app palconew_customization_app --verbose
```

## What Gets Installed

### 33 Custom Fields Across 9 DocTypes:

1. **Sales Invoice** (5 fields)
   - Child Customer Selection
   - Arabic Child Name
   - Comments
   - Is Bumped
   - Order Type

2. **Customer** (6 fields)
   - Arabic Name
   - English Name
   - Customer Code
   - Child Customer Tab
   - Child Customers Section
   - Child Customers Table

3. **Item** (4 fields)
   - Grade Tab
   - Grade Section
   - Grade Selection (A/B/C)
   - Arabic Name

4. **Employee** (11 fields)
   - Arabic Name
   - Designation Arabic
   - Designation Based On SA
   - Designation Based On SA Arabic
   - Social Affairs Data Section
   - Civil ID
   - Issue Date
   - Expiry Date
   - Residence Number
   - Country (260+ Arabic countries)

5. **Payment Entry** (1 field)
   - Beneficiary Name (Arabic/English)

6. **Journal Entry** (1 field)
   - Reference Number

7. **Purchase Invoice** (3 fields)
   - Supplier View Name
   - Supplier Voucher Number
   - Fetch Supplier Info Button

8. **Purchase Receipt** (1 field)
   - Supplier EN Name

9. **Supplier** (1 field)
   - Supplier CN Name

## Checking Custom Fields

After installation, log into your site and check:

### Sales Invoice
Go to: **Selling > Sales Invoice > New**
Look for custom fields after the Customer field

### Customer
Go to: **Selling > Customer > New**
Look for Arabic Name, Customer Code, and Child Customer tab

### Item
Go to: **Stock > Item > New**
Look for the new "Grade" tab

### Employee
Go to: **HR > Employee > New**
Look for Arabic Name and Social Affairs Data section

## Troubleshooting

### Fields not visible?
```bash
bench --site your-site-name clear-cache
bench --site your-site-name migrate
bench restart
```

### Tests failing?
```bash
# Check if app is properly installed
bench --site your-site-name list-apps

# Reinstall if needed
bench --site your-site-name install-app palconew_customization_app --force
bench --site your-site-name migrate
```

### Import errors?
```bash
# Reinstall Python package
pip install -e apps/palconew_customization_app
bench restart
```

## Files Created

The app includes:
- ✅ 33 custom field definitions
- ✅ Automatic installation system
- ✅ 30+ unit tests
- ✅ Comprehensive documentation
- ✅ Clean, maintainable code structure

## Documentation

- `README.md` - Full documentation
- `INSTALLATION_GUIDE.md` - Detailed installation guide
- `EXCLUDED_FIELDS.md` - Info on excluded fields (POSA, HR)
- `PROJECT_SUMMARY.md` - Complete project overview

## Next Steps

1. ✅ Installation complete
2. → Train users on new fields
3. → Customize field properties if needed
4. → Add client scripts for interactivity
5. → Update print formats
6. → Configure reports

## Support

For issues or questions:
1. Check the detailed `INSTALLATION_GUIDE.md`
2. Review test cases in `test_custom_fields.py`
3. Check logs: `tail -f sites/your-site-name/logs/web.log`

---

**Congratulations!** Your custom fields are now installed and ready to use.

