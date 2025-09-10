# Copyright (c) 2025, Omar and contributors
# For license information, please see license.txt

import frappe


def execute(filters=None):
    # الاعمدة التي تحب اظهارها
    columns = [
        {"label": "Customer", "fieldname": "customer", "fieldtype": "Link","options": "Customer", "width": 150},
        {"label": "Purchase Time", "fieldname": "purchase_time", "fieldtype": "Datatime", "width": 200},
        {"label": "Purchased Cards", "fieldname": "purchased_cards", "fieldtype": "Table", "width": 200},
        {"label": "Total Amount", "fieldname":"total_amount", "fieldtype": "Currency", "width": 200},
        {"label": "Status", "fieldname": "status", "fieldtype": "Select","width": 200},
        {"label": "Internet Card", "fieldname": "internet_card", "fieldtype": "Data","width": 200},
		{"label": "Category", "fieldname": "category", "fieldtype": "Data","width": 200},
		{"label": "Price", "fieldname": "price", "fieldtype": "Currency","width": 200},
		{"label": "Network", "fieldname": "network", "fieldtype": "Data","width": 200},
 
 
		
    ]


    # Filters
    conditions = []
    values = {}
    
	    # تأكد أن أسماء الفلاتر في Python نفس اللي في ملف JS
    if filters.get("customer"):
        conditions.append("customer = %(customer)s")
        values["customer"] = filters.get("customer")

    if filters.get("purchase_time"):
        conditions.append("purchase_time = %(purchase_time)s")
        values["purchase_time"] = filters.get("purchase_time")
        
    if filters.get("total_amount"):
        conditions.append("total_amount = %(total_amount)s")
        values["total_amount"] = filters.get("total_amount")
        
	

    where_clause = ""
    if conditions:
        where_clause = " WHERE " + " AND ".join(conditions)
        
        
    # استعلام يجمع Parent + Child
    data = frappe.db.sql(f"""
        SELECT
            cp.customer,
            cp.purchase_time,
            cp.total_amount,
            cp.status,
            pc.internet_card,
            pc.category,
            pc.price,
            pc.network
        FROM `tabCard Purchase` cp
        JOIN `tabPurchased Card` pc ON pc.parent = cp.name
        {where_clause}
        ORDER BY cp.creation DESC
    """, values, as_dict=True)
    
		# حساب مجموع السعر
    total_amount = sum(d['total_amount'] for d in data if d['total_amount'] is not None)
    

	    # حساب الإحصائيات
    draft = sum(1 for d in data if d['status'] == 'Draft')
    completed = sum(1 for d in data if d['status'] == 'Completed')
    cancelled = sum(1 for d in data if d['status'] == 'Cancelled')
    submitted = sum(1 for d in data if d['status'] == 'Submitted')

    

	    # ظهور الأحصائيات   
    report_summary = [
        {"value": draft, "indicator": "Yellow", "label": "Draft Cards", "datatype": "Int"},
        {"value": completed, "indicator": "Green", "label": "Completed Cards", "datatype": "Int"},
        {"value": cancelled, "indicator": "Red", "label": "Cancelled Cards", "datatype": "Int"},
        {"value": submitted, "indicator": "Blue", "label": "Submitted Cards", "datatype": "Int"},
        {"value": total_amount, "indicator": "White", "label": "Total Amount", "datatype": "Currency", "currency": "YER"}  # عدل العملة حسب استخدامك
    ]
    


	    # الرسم البياني
    chart = {
        "data": {
            "labels": ["Draft", "Completed", "Cancelled","Submitted"],
            "datasets": [
                {
                    "name": "Card Status",
                    "values": [draft, completed, submitted,cancelled]
                }
            ]
        },
        "type": "pie"  # نوع المخطط: دائري
    }	
 

     
    return columns, data, None, chart, report_summary
