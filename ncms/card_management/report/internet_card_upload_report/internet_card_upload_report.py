# Copyright (c) 2025, Omar and contributors
# For license information, please see license.txt

import frappe


def execute(filters=None):
    # الاعمدة التي تحب اظهارها
    columns = [
        {"label": "Upload Date", "fieldname": "upload_date", "fieldtype": "Date", "width": 150},
        {"label": "Total Card", "fieldname": "total_card", "fieldtype": "int", "width": 200},
        {"label": "Total Amount", "fieldname": "total_amount", "fieldtype": "Currency", "width": 200},
        {"label": "Upload Status", "fieldname":"upload_status", "fieldtype": "Select", "width": 200},
        {"label": "Uploaded By", "fieldname": "uploaded_by", "fieldtype": "Link", "options": "User", "width": 200},
        {"label": "Card code", "fieldname":"card_code", "fieldtype": "Data", "width": 200},
        {"label": "Category", "fieldname":"category", "fieldtype": "Data", "width": 200},
        {"label": "Network", "fieldname":"network", "fieldtype": "Data", "width": 200},
        {"label": "Price", "fieldname":"price", "fieldtype": "Currency", "width": 200},
 
		
    ]


    # Filters
    conditions = []
    values = {}
    
	    # تأكد أن أسماء الفلاتر في Python نفس اللي في ملف JS
    if filters.get("total_card"):
        conditions.append("total_card = %(total_card)s")
        values["total_card"] = filters.get("total_card")

    if filters.get("upload_date"):
        conditions.append("upload_date = %(upload_date)s")
        values["upload_date"] = filters.get("upload_date")
        
    if filters.get("total_amount"):
        conditions.append("total_amount = %(total_amount)s")
        values["total_amount"] = filters.get("total_amount")
	

    where_clause = ""
    if conditions:
        where_clause = " WHERE " + " AND ".join(conditions)
        
        
    # استعلام يجمع Parent + Child
    data = frappe.db.sql(f"""
        SELECT
            cp.upload_date,
            cp.total_card,
            cp.total_amount,
            cp.upload_status,
            cp.uploaded_by,  -- ✅ أخذناه من الـ Parent
            pc.card_code,
            pc.category,
            pc.network,
            pc.price
        FROM `tabInternet Card Upload` cp
        JOIN `tabCards` pc ON pc.parent = cp.name
        {where_clause}
        ORDER BY cp.creation DESC
        """, values, as_dict=True)

    
		# حساب مجموع السعر
    total_amount = sum(d['total_amount'] for d in data if d['total_amount'] is not None)
    

	    # حساب الإحصائيات
    draft = sum(1 for d in data if d['upload_status'] == 'Draft')
    completed = sum(1 for d in data if d['upload_status'] == 'Completed')
    error = sum(1 for d in data if d['upload_status'] == 'Error')
    

	    # ظهور الأحصائيات   
    report_summary = [
        {"value": draft, "indicator": "Blue", "label": "Draft Cards", "datatype": "Int"},
        {"value": completed, "indicator": "Green", "label": "Completed Cards", "datatype": "Int"},
        {"value": error, "indicator": "Red", "label": "Error Cards", "datatype": "Int"},
        {"value": total_amount, "indicator": "White", "label": "Total Amount", "datatype": "Currency", "currency": "YER"}  # عدل العملة حسب استخدامك
    ]
    


	    # الرسم البياني
    chart = {
        "data": {
            "labels": ["Draft", "Completed", "Error"],
            "datasets": [
                {
                    "name": "Card Status",
                    "values": [draft, completed, error]
                }
            ]
        },
        "type": "pie"  # نوع المخطط: دائري
    }	
 

     
    return columns, data, None, chart, report_summary
