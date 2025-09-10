# Copyright (c) 2025, Omar and contributors
# For license information, please see license.txt

import frappe

# بداية التقرير
def execute(filters=None):


    # الاعمدة التي تحب اظهارها
    columns = [
        {"label": "Card Code", "fieldname": "card_code", "fieldtype": "Data", "width": 150},
        {"label": "Price", "fieldname": "price", "fieldtype": "Currency", "width": 200},
        {"label": "Status", "fieldname": "status", "fieldtype": "Data", "width": 200},
        {"label": "Category", "fieldname":"category", "fieldtype": "Data", "width": 200},
        {"label": "Assigned to", "fieldname": "assigned_to", "fieldtype": "Link", "options": "User", "width": 200},
        {"label": "Network", "fieldname": "network", "fieldtype": "Link", "options": "Network", "width": 200},
		
    ]

    # Filters
    conditions = []
    values = {}

    # تأكد أن أسماء الفلاتر في Python نفس اللي في ملف JS
    if filters.get("network"):
        conditions.append("network = %(network)s")
        values["network"] = filters.get("network")

    if filters.get("category"):
        conditions.append("category = %(category)s")
        values["category"] = filters.get("category")
        
    if filters.get("status"):
        conditions.append("status = %(status)s")
        values["status"] = filters.get("status")

    where_clause = ""
    if conditions:
        where_clause = " WHERE " + " AND ".join(conditions)


    # استعلام مع الفلترة
    data = frappe.db.sql(f"""
        SELECT card_code, price, status, category, assigned_to, network
        FROM `tabInternet Card`
        {where_clause}
        ORDER BY creation DESC
    """, values, as_dict=True)
    

	# حساب مجموع السعر
    total_price = sum(d['price'] for d in data if d['price'] is not None)
    

    # حساب الإحصائيات
    used = sum(1 for d in data if d['status'] == 'Used')
    available = sum(1 for d in data if d['status'] == 'Available')
    expired = sum(1 for d in data if d['status'] == 'Expired')
    disabled = sum(1 for d in data if d['status'] == 'Disabled')


    # ظهور الأحصائيات   
    report_summary = [
        {"value": used, "indicator": "Blue", "label": "Used Cards", "datatype": "Int"},
        {"value": available, "indicator": "Green", "label": "Available Cards", "datatype": "Int"},
        {"value": expired, "indicator": "Yellow", "label": "Expired Cards", "datatype": "Int"},
        {"value": disabled, "indicator": "Red", "label": "Disabled Cards", "datatype": "Int"},
        {"value": total_price, "indicator": "White", "label": "Total Price", "datatype": "Currency", "currency": "USD"}  # عدل العملة حسب استخدامك
    ]

    
    # الرسم البياني
    chart = {
        "data": {
            "labels": ["Used", "Available", "Expired", "Disabled"],
            "datasets": [
                {
                    "name": "Card Status",
                    "values": [used, available, expired, disabled]
                }
            ]
        },
        "type": "pie"  # نوع المخطط: دائري
    }	
 

     
    return columns, data, None, chart, report_summary
