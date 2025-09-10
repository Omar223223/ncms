# Copyright (c) 2025, Omar and contributors
# For license information, please see license.txt

import frappe

def execute(filters=None):
    # الأعمدة التي تحب اظهارها
    columns = [
        {"label": "Network Name", "fieldname": "network_name", "fieldtype": "Data", "width": 150},
        {"label": "Network Code", "fieldname": "network_code", "fieldtype": "Data", "width": 200},
        {"label": "Owner User", "fieldname": "owner_user", "fieldtype": "Link","options":"User","width": 200},
        {"label": "Region", "fieldname": "region", "fieldtype": "Data","width": 200},
        {"label": "Network Type", "fieldname": "network_type", "fieldtype": "Select","width": 200},
        {"label": "Is Active", "fieldname": "is_active", "fieldtype": "Check","width": 200},
    ]

    # Filters
    conditions = []
    values = {}

    if filters.get("network_name"):
        conditions.append("network_name = %(network_name)s")
        values["network_name"] = filters.get("network_name")

    if filters.get("owner_user"):
        conditions.append("owner_user = %(owner_user)s")
        values["owner_user"] = filters.get("owner_user")

    if filters.get("network_type"):
        conditions.append("network_type = %(network_type)s")
        values["network_type"] = filters.get("network_type")

    if filters.get("region"):
        conditions.append("region = %(region)s")
        values["region"] = filters.get("region")

    where_clause = ""
    if conditions:
        where_clause = " WHERE " + " AND ".join(conditions)

    # استعلام مع الفلترة
    data = frappe.db.sql(f"""
        SELECT network_name, network_code, network_type, owner_user, region, is_active
        FROM `tabNetwork`
        {where_clause}
        ORDER BY creation DESC
    """, values, as_dict=True)
    
		    # حساب الإحصائيات
    fiber = sum(1 for d in data if d['network_type'] == 'Fiber')
    wifi = sum(1 for d in data if d['network_type'] == 'WiFi')
    g = sum(1 for d in data if d['network_type'] == '4G')
    dsl = sum(1 for d in data if d['network_type'] == 'DSL')
    satellite = sum(1 for d in data if d['network_type'] == 'Satellite')
    worldwide = sum(1 for d in data if d['network_type'] == 'worldwide')
    

	    # ظهور الأحصائيات   
    report_summary = [
        {"value": fiber, "indicator": "Blue", "label": "Fiber Network", "datatype": "Int"},
        {"value": wifi, "indicator": "Green", "label": "WIFI Network", "datatype": "Int"},
        {"value": g, "indicator": "Red", "label": "4G Network", "datatype": "Int"},
        {"value": dsl, "indicator": "White", "label": "DSL Network", "datatype": "Int"},  
        {"value": satellite, "indicator": "Red", "label": "Satellite Network", "datatype": "Int"},
        {"value": worldwide, "indicator": "Red", "label": "Worldwide Network", "datatype": "Int"}
    ]
    


	    # الرسم البياني
    chart = {
        "data": {
            "labels": ["Fiber", "WIFI", "4G","DSL","Satellite","Worldwide"],
            "datasets": [
                {
                    "name": "Card Status",
                    "values": [fiber, wifi, g,dsl,satellite,worldwide]
                }
            ]
        },
        "type": "pie"  # نوع المخطط: دائري
    }	


    # ترجع فقط الأعمدة والبيانات
    return columns, data, None, chart, report_summary
