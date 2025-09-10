// Copyright (c) 2025, Omar and contributors
// For license information, please see license.txt

frappe.query_reports["Network Report"] = {

	// الحقول التي تحب اظهارها لعمل الفلتره
    "filters": [
        {
            "fieldname": "network_name",
            "label": __("Network Name"),
            "fieldtype": "Date",
            "default": "",
            "reqd": 0
        },
        {
            "fieldname": "owner_user",
            "label": __("Owner User"),
            "fieldtype": "Link",
			"options":"User",
            "default": "",
            "reqd": 0
        },
		{
            "fieldname": "network_type",
            "label": __("Network Type"),
            "fieldtype": "Select",
            "options": "\nFiber\nWiFi\n4G\nDSL\nSatellite\nworldwide",
            "default": "",
            "reqd": 0
        },
		{
            "fieldname": "region",
            "label": __("Region"),
            "fieldtype": "Data",
            "default": "",
            "reqd": 0
        }
    ],



	    onload: function(report) {

        // زر تحديث التقرير
        report.page.add_inner_button(__("Refresh"), function() {
            report.refresh();
        });

        // زر تصدير Excel
        report.page.add_inner_button(__("تصدير Excel"), function() {
            report.export_report();
        });

		// زر طباعة التقرير
        report.page.add_inner_button(__("Print"), function() {
            printReport(report);
        });
		
    },



     // بدايه والاساس لعمل الوان الخلايا 
    formatter: function(value, row, column, data, default_formatter) {
        let formatted_value = default_formatter(value, row, column, data);




		        // تلوين خلايا حالة status
        if (column.fieldname === "network_type") {
            if (value === "Fiber") {
                formatted_value = `<span style="color: yellow; font-weight: bold;">${value}</span>`;
            } else if (value === "WiFi") {
                formatted_value = `<span style="color: green; font-weight: bold;">${value}</span>`;
            } else if (value === "4G") {
                formatted_value = `<span style="color: green; font-weight: bold;">${value}</span>`;
            } 
			  else if (value === "DSL") {
                formatted_value = `<span style="color: yellow; font-weight: bold;">${value}</span>`;
            } else if (value === "Satellite") {
                formatted_value = `<span style="color: blue; font-weight: bold;">${value}</span>`;
            } 
			  else if (value === "worldwide") {
                formatted_value = `<span style="color: red; font-weight: bold;">${value}</span>`;
			  }
        }



        // تلوين الصف كامل إذا الحالة Error (خلفية خمراء)
        if (data.network_type === "worldwide") {
            return `<div style="background-color: #5d1a12ff;">${formatted_value}</div>`;
        }

        return formatted_value;
    }





};

