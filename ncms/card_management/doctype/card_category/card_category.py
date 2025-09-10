# Copyright (c) 2025, Omar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document




class CardCategory(Document): # كلاس اسمو باسم ال doctype

    # ---------------------- دوال اساسية ---------------------------

    def validate(self): # 
        self.validate_fields()
       


    # ----------------------  دوال خاصة --------------------------

    def validate_fields(self):
        if not self.category_name:
            frappe.throw("يرجى إدخال اسم الفئة.") # اذا تركت الحقل فارغ يطلع هذه الرسالة






 





