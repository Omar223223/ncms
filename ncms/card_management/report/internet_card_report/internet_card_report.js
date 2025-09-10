// Copyright (c) 2025, Omar and contributors
// For license information, please see license.txt

frappe.query_reports["Internet Card Report"] = {
    filters: [
        {
            fieldname: "network",
            label: __("Network"),
            fieldtype: "Link",
            options: "Network",
            reqd: 0
        },
        {
            fieldname: "category",
            label: __("Category"),
            fieldtype: "Link",
            options: "Card Category",
            reqd: 0
        },
        {
            fieldname: "status",
            label: __("Status"),
            fieldtype: "Select",
            options: "\nActive\nInactive\nUsed",
            reqd: 0
        }
    ]
};

