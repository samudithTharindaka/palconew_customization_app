import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def after_sync():
    """
    Called after migrate/sync to ensure custom fields are properly installed
    """
    create_palconew_custom_fields()


def create_palconew_custom_fields():
    """
    Create all custom fields for Palconew customizations
    """
    custom_fields = get_custom_fields()
    
    frappe.logger().info("Creating Palconew custom fields...")
    create_custom_fields(custom_fields, update=True)
    frappe.logger().info("Palconew custom fields created successfully")


def get_custom_fields():
    """
    Returns a dictionary of custom fields organized by doctype
    """
    return {
        "Sales Invoice": get_sales_invoice_fields(),
        "Customer": get_customer_fields(),
        "Item": get_item_fields(),
        "Employee": get_employee_fields(),
        "Payment Entry": get_payment_entry_fields(),
        "Journal Entry": get_journal_entry_fields(),
        "Purchase Invoice": get_purchase_invoice_fields(),
        "Purchase Receipt": get_purchase_receipt_fields(),
        "Supplier": get_supplier_fields(),
    }


def get_sales_invoice_fields():
    """Custom fields for Sales Invoice DocType"""
    return [
        {
            "fieldname": "custom_child_customer_selection",
            "label": "Child Customer Selection",
            "fieldtype": "Select",
            "insert_after": "customer",
            "in_standard_filter": 1,
            "in_list_view": 1,
            "translatable": 1
        },
        {
            "fieldname": "custom_arabic_child_name",
            "label": "Arabic Child Name",
            "fieldtype": "Data",
            "insert_after": "custom_child_customer_selection",
            "in_standard_filter": 1,
            "in_list_view": 1,
            "read_only": 1,
            "translatable": 1,
            "in_global_search": 1
        },
        {
            "fieldname": "custom_order_type",
            "label": "Order Type",
            "fieldtype": "Select",
            "insert_after": "custom_is_bumped",
            "options": "\nDine In\nDrive 2ru\nTake Away",
            "translatable": 1
        },
        {
            "fieldname": "custom_is_bumped",
            "label": "Is Bumped",
            "fieldtype": "Check",
            "insert_after": "custom_comments"
        },
        {
            "fieldname": "custom_comments",
            "label": "Comments",
            "fieldtype": "Small Text",
            "insert_after": "customer",
            "in_list_view": 1
        }
    ]


def get_customer_fields():
    """Custom fields for Customer DocType"""
    return [
        # NOTE: Child Customer tab and table fields are commented out
        # because the "Child Customers" DocType doesn't exist in this installation.
        # Uncomment and install after creating the Child Customers DocType if needed.
        # {
        #     "fieldname": "custom_child_customer",
        #     "label": "Child Customer",
        #     "fieldtype": "Tab Break",
        #     "insert_after": "portal_users"
        # },
        # {
        #     "fieldname": "custom_add_child_custoemrs",
        #     "label": "Add Child Customers",
        #     "fieldtype": "Section Break",
        #     "insert_after": "custom_child_customer"
        # },
        # {
        #     "fieldname": "custom_child_customers",
        #     "label": "Child Customers",
        #     "fieldtype": "Table",
        #     "insert_after": "custom_add_child_custoemrs",
        #     "options": "Child Customers"
        # },
        {
            "fieldname": "custom_arabic_name",
            "label": "Arabic Name",
            "fieldtype": "Data",
            "insert_after": "customer_name",
            "in_standard_filter": 1,
            "in_list_view": 1,
            "translatable": 1,
            "in_global_search": 1,
            "bold": 1
        },
        {
            "fieldname": "custom_customer_code",
            "label": "Customer Code",
            "fieldtype": "Data",
            "insert_after": "custom_arabic_name",
            "in_standard_filter": 1,
            "translatable": 1,
            "in_global_search": 1
        },
        {
            "fieldname": "custom_english_name",
            "label": "English Name",
            "fieldtype": "Data",
            "insert_after": "custom_customer_code",
            "in_standard_filter": 1,
            "in_list_view": 1,
            "translatable": 1,
            "in_global_search": 1,
            "bold": 1
        }
    ]


def get_item_fields():
    """Custom fields for Item DocType"""
    return [
        {
            "fieldname": "custom_tab_11",
            "label": "Grade",
            "fieldtype": "Tab Break",
            "insert_after": "total_projected_qty"
        },
        {
            "fieldname": "custom_grade_",
            "label": "Grade",
            "fieldtype": "Section Break",
            "insert_after": "custom_tab_11"
        },
        {
            "fieldname": "custom_grade_selection",
            "label": "Grade Selection",
            "fieldtype": "Select",
            "insert_after": "custom_grade_",
            "options": "A\nB\nC",
            "in_standard_filter": 1,
            "in_list_view": 1,
            "translatable": 1
        },
        {
            "fieldname": "custom_arabic_name",
            "label": "Arabic Name",
            "fieldtype": "Data",
            "insert_after": "stock_uom",
            "translatable": 1
        }
    ]


def get_employee_fields():
    """Custom fields for Employee DocType"""
    return [
        {
            "fieldname": "custom_arabic_name",
            "label": "Arabic Name",
            "fieldtype": "Data",
            "insert_after": "employee_name",
            "translatable": 1
        },
        {
            "fieldname": "custom_desingation_arabic",
            "label": "Designation Arabic",
            "fieldtype": "Data",
            "insert_after": "designation",
            "translatable": 1
        },
        {
            "fieldname": "custom_designation_based_on_sa",
            "label": "Designation Based On SA",
            "fieldtype": "Data",
            "insert_after": "reports_to",
            "translatable": 1
        },
        {
            "fieldname": "custom_designation_based_on_sa_arabic",
            "label": "Designation Based On SA Arabic",
            "fieldtype": "Data",
            "insert_after": "custom_designation_based_on_sa",
            "translatable": 1
        },
        {
            "fieldname": "custom_social_affaies_data",
            "label": "Social Affairs Data",
            "fieldtype": "Section Break",
            "insert_after": "place_of_issue"
        },
        {
            "fieldname": "custom_civil_id",
            "label": "Civil ID",
            "fieldtype": "Data",
            "insert_after": "custom_social_affaies_data",
            "translatable": 1
        },
        {
            "fieldname": "custom_issue_date",
            "label": "Issue Date",
            "fieldtype": "Date",
            "insert_after": "custom_civil_id"
        },
        {
            "fieldname": "custom_expiry_date",
            "label": "Expiry Date",
            "fieldtype": "Date",
            "insert_after": "custom_issue_date"
        },
        {
            "fieldname": "custom_column_break_cfmz7",
            "label": "",
            "fieldtype": "Column Break",
            "insert_after": "custom_expiry_date"
        },
        {
            "fieldname": "custom_residance_number",
            "label": "Residence Number",
            "fieldtype": "Data",
            "insert_after": "custom_column_break_cfmz7",
            "translatable": 1
        },
        {
            "fieldname": "custom_country",
            "label": "Country",
            "fieldtype": "Select",
            "insert_after": "valid_upto",
            "options": get_country_options(),
            "translatable": 1
        }
    ]


def get_payment_entry_fields():
    """Custom fields for Payment Entry DocType"""
    return [
        {
            "fieldname": "custom_benficiary_name",
            "label": "Beneficiary Name - اسم المستفيد",
            "fieldtype": "Data",
            "insert_after": "mode_of_payment",
            "translatable": 1
        }
    ]


def get_journal_entry_fields():
    """Custom fields for Journal Entry DocType"""
    return [
        {
            "fieldname": "custom_reference_number_copy",
            "label": "Reference Number",
            "fieldtype": "Data",
            "insert_after": "cheque_no",
            "in_list_view": 1,
            "no_copy": 1,
            "depends_on": 'eval:doc.voucher_type == "Bank Entry"',
            "in_global_search": 1
        }
    ]


def get_purchase_invoice_fields():
    """Custom fields for Purchase Invoice DocType"""
    return [
        {
            "fieldname": "custom_supplier_view_name",
            "label": "Supplier View Name",
            "fieldtype": "Data",
            "insert_after": "company",
            "in_list_view": 1,
            "read_only": 1,
            "fetch_from": "supplier.custom_supplier_cn_name",
            "translatable": 1
        },
        {
            "fieldname": "custom_supplier_voucher_number",
            "label": "Supplier Voucher Number",
            "fieldtype": "Data",
            "insert_after": "bill_no",
            "translatable": 1
        },
        {
            "fieldname": "custom_fetch_supplier_info_button",
            "label": "Fetch Supplier Info Button",
            "fieldtype": "HTML",
            "insert_after": "supplier_invoice_details"
        }
    ]


def get_purchase_receipt_fields():
    """Custom fields for Purchase Receipt DocType"""
    return [
        {
            "fieldname": "custom_supplier_en_name",
            "label": "Supplier EN Name",
            "fieldtype": "Data",
            "insert_after": "subcontracting_receipt",
            "read_only": 1,
            "fetch_on_save_if_empty": 1,
            "fetch_from": "supplier.custom_supplier_cn_name",
            "translatable": 1
        }
    ]


def get_supplier_fields():
    """Custom fields for Supplier DocType"""
    return [
        {
            "fieldname": "custom_supplier_cn_name",
            "label": "Supplier CN Name",
            "fieldtype": "Data",
            "insert_after": "supplier_name",
            "in_standard_filter": 1,
            "in_list_view": 1,
            "in_global_search": 1,
            "bold": 1,
            "translatable": 1
        }
    ]


def get_country_options():
    """Returns the country options in Arabic"""
    return """آيسلندا
أذربيجان
أرمينيا
أروبا
أستراليا
أفغانستان
ألبانيا
ألمانيا
أنتاركتيكا
أنتيغوا وبربودا
أندورا
أنغولا
أنغويلا
أورغواي
أوزبكستان
أوغندا
أوقيانوسيا النائية
أوكرانيا
أيرلندا
إثيوبيا
إريتريا
إسبانيا
إستونيا
إسواتيني
إندونيسيا
إيران
إيطاليا
فلسطين
الأرجنتين
الأردن
الأقاليم الجنوبية الفرنسية
الأمم المتحدة
الإقليم البريطاني في المحيط الهندي
الإكوادور
الإمارات العربية المتحدة
البحرين
البرازيل
البرتغال
البوسنة والهرسك
التشيك
الجبل الأسود
الجزائر
الدانمرك
الرأس الأخضر
السلفادور
السنغال
السودان
السويد
الصحراء الغربية
الصومال
الصين
العراق
الغابون
الفاتيكان
الفلبين
الكاميرون
الكونغو - برازافيل
الكونغو - كينشاسا
الكويت
المغرب
المكسيك
المملكة العربية السعودية
المملكة المتحدة
النرويج
النمسا
النيجر
الهند
الولايات المتحدة
اليابان
اليمن
اليونان
بابوا غينيا الجديدة
باراغواي
باكستان
بالاو
بربادوس
برمودا
بروناي
بلجيكا
بلغاريا
بليز
بنغلاديش
بنما
بنين
بوتان
بوتسوانا
بورتوريكو
بوركينا فاسو
بوروندي
بولندا
بوليفيا
بولينيزيا الفرنسية
بيرو
بيلاروس
تايلاند
تايوان
تركمانستان
تركيا
تريستان دا كونا
ترينيداد وتوباغو
تشاد
تشيلي
تنزانيا
توغو
توفالو
توكيلاو
تونس
تونغا
تيمور - ليشتي
جامايكا
جبل طارق
جزر آلاند
جزر البهاما
جزر القمر
جزر الكناري
جزر المارتينيك
جزر المالديف
جزر الولايات المتحدة النائية
جزر بيتكيرن
جزر توركس وكايكوس
جزر سليمان
جزر فارو
جزر فوكلاند
جزر فيرجن الأمريكية
جزر فيرجن البريطانية
جزر كايمان
جزر كوك
جزر كوكوس (كيلينغ)
جزر مارشال
جزر ماريانا الشمالية
جزر والس وفوتونا
جزيرة أسينشيون
جزيرة بوفيه
جزيرة كريسماس
جزيرة كليبيرتون
جزيرة مان
جزيرة نورفولك
جزيرة هيرد وجزر ماكدونالد
جمهورية أفريقيا الوسطى
جمهورية الدومينيكان
جنوب أفريقيا
جنوب السودان
جورجيا
جورجيا الجنوبية وجزر ساندويتش الجنوبية
جيبوتي
جيرسي
دومينيكا
دييغو غارسيا
رواندا
روسيا
رومانيا
روينيون
زامبيا
زيمبابوي
ساحل العاج
ساموا
ساموا الأمريكية
سان بارتليمي
سان بيير ومكويلون
سان مارتن
سان مارينو
سانت فنسنت وجزر غرينادين
سانت كيتس ونيفيس
سانت لوسيا
سانت مارتن
سانت هيلينا
ساو تومي وبرينسيبي
سريلانكا
سفالبارد وجان ماين
سلوفاكيا
سلوفينيا
سنغافورة
سوريا
سورينام
سويسرا
سيراليون
سيشل
سيوتا وميليلا
صربيا
طاجيكستان
عُمان
غامبيا
غانا
غرينادا
غرينلاند
غواتيمالا
غوادلوب
غوام
غويانا الفرنسية
غيانا
غيرنزي
غينيا
غينيا الاستوائية
غينيا بيساو
فانواتو
فرنسا
فنزويلا
فنلندا
فيتنام
فيجي
قبرص
قطر
قيرغيزستان
كازاخستان
كاليدونيا الجديدة
كرواتيا
كمبوديا
كندا
كوبا
كوراساو
كوريا الجنوبية
كوريا الشمالية
كوستاريكا
كوسوفو
كولومبيا
كيريباتي
كينيا
لاتفيا
لاوس
لبنان
لكنات تجريبية ثنائية الاتجاه
لكنات تجريبية غير أصلية
لوكسمبورغ
ليبيا
ليبيريا
ليتوانيا
ليختنشتاين
ليسوتو
مالطا
مالي
ماليزيا
مايوت
مدغشقر
مصر
مقدونيا الشمالية
ملاوي
منطقة اليورو
منطقة ماكاو الإدارية الخاصة
منغوليا
موريتانيا
موريشيوس
موزمبيق
مولدوفا
موناكو
مونتسرات
ميانمار (بورما)
ميكرونيزيا
ناميبيا
ناورو
نيبال
نيجيريا
نيكاراغوا
نيوزيلندا
نيوي
هايتي
هندوراس
هنغاريا
هولندا
هولندا الكاريبية
هونغ كونغ الصينية (منطقة إدارية خاصة)"""

