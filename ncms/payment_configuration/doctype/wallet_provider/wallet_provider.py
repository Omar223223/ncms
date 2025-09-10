# Copyright (c) 2025, Omar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class WalletProvider(Document):

   # ------------- دوال اساسية -----------------


    def validate(self):
        self.ensure_required_fields()
        self.normalize_provider_code()
  


    # ---------- دوال خاصة  ----------

    def ensure_required_fields(self):
        if not self.provider_name:
            frappe.throw("الرجاء إدخال اسم المزوّد.")
        if not self.provider_code:
            frappe.throw("الرجاء إدخال رمز المزوّد.")
        if not self.api_key:
            frappe.throw("الرجاء إدخال مفتاح الـ API.")
     


    def normalize_provider_code(self):
        # تحويل رمز المزوّد إلى حروف كبيرة
        if self.provider_code:
            self.provider_code = self.provider_code.upper().strip()



