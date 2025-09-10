// Copyright (c) 2025, Omar and contributors
// For license information, please see license.txt

frappe.query_reports["Internet Card Upload Report"] = {


	// الحقول التي تحب اظهارها لعمل الفلتره
    "filters": [
        {
            "fieldname": "upload_date",
            "label": __("Upload Date"),
            "fieldtype": "Date",
            "default": "",
            "reqd": 0
        },
        {
            "fieldname": "total_card",
            "label": __("Total Card"),
            "fieldtype": "Int",
            "default": "",
            "reqd": 0
        },
		{
            "fieldname": "upload_status",
            "label": __("Upload Status"),
            "fieldtype": "Select",
            "options": "\nDraft\nCompleted\nError",
            "default": "",
            "reqd": 0
        },
		{
            "fieldname": "total_amount",
            "label": __("Total Amount"),
            "fieldtype": "Currency",
            "default": "",
            "reqd": 0
        },
		{
            "fieldname": "uploaded_by",
            "label": __("Uploaded By"),
            "fieldtype": "Link",
			"option":"User",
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
        if (column.fieldname === "upload_status") {
            if (value === "Draft") {
                formatted_value = `<span style="color: yellow; font-weight: bold;">${value}</span>`;
            } else if (value === "Completed") {
                formatted_value = `<span style="color: green; font-weight: bold;">${value}</span>`;
            } else if (value === "Error") {
                formatted_value = `<span style="color: red; font-weight: bold;">${value}</span>`;
            } 
        }


        // تلوين سعر أكبر من 300 باللون الأحمر
        if (column.fieldname === "total_amount" && value > 300) {
            formatted_value = `<span style="color:Red ; font-weight: bold;">${value}</span>`;
        }


        // تلوين الصف كامل إذا الحالة Error (خلفية خمراء)
        if (data.upload_status === "Error") {
            return `<div style="background-color: #5d1a12ff;">${formatted_value}</div>`;
        }

        return formatted_value;
    }





};
