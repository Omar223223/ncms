// Copyright (c) 2025, Omar and contributors
// For license information, please see license.txt


frappe.query_reports["Internet Card Reports"] = {


	// الحقول التي تحب اظهارها لعمل الفلتره
    "filters": [
        {
            "fieldname": "network",
            "label": __("Network"),
            "fieldtype": "Link",
            "options": "Network",
            "default": "",
            "reqd": 0
        },
        {
            "fieldname": "category",
            "label": __("Category"),
            "fieldtype": "Link",
            "options": "Card Category",
            "default": "",
            "reqd": 0
        },
		{
            "fieldname": "status",
            "label": __("Status"),
            "fieldtype": "Select",
            "options": "\nUsed\nAvailable\nExpired\nDisabled",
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
        if (column.fieldname === "status") {
            if (value === "Expired") {
                formatted_value = `<span style="color: grey; font-weight: bold;">${value}</span>`;
            } else if (value === "Available") {
                formatted_value = `<span style="color: green; font-weight: bold;">${value}</span>`;
            } else if (value === "Used") {
                formatted_value = `<span style="color: blue; font-weight: bold;">${value}</span>`;
            } else if (value === "Disabled") {
                formatted_value = `<span style="color: red; font-style: italic;">${value}</span>`;
            }
        }


        // تلوين سعر أكبر من 300 باللون الأحمر
        if (column.fieldname === "price" && value > 300) {
            formatted_value = `<span style="color:Red ; font-weight: bold;">${value}</span>`;
        }


        // تلوين الصف كامل إذا الحالة Disabled (خلفية خمراء)
        if (data.status === "Disabled") {
            return `<div style="background-color: #5d1a12ff;">${formatted_value}</div>`;
        }

        return formatted_value;
    }
    
};



