# Copyright (c) 2025, Omar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class PaymentMethod(Document):

   # --------------- دوال اساسية ---------------------

    def validate(self):
        self.check_required_fields()
        self.ensure_fee_is_positive()
        self.notify_if_inactive()



    # ---------------- دوال منطقية -------------------

    def check_required_fields(self):
        if not self.method_name:
            frappe.throw("يرجى إدخال اسم طريقة الدفع.")
        if not self.provider:
            frappe.throw("يرجى تحديد المزوّد المرتبط.")
      

    def ensure_fee_is_positive(self):
        if self.fees is not None and self.fees < 0:
            frappe.throw("الرسوم يجب أن تكون رقمًا موجبًا أو صفر.")

    def notify_if_inactive(self):
        if not self.is_active:
            frappe.msgprint("🔔 طريقة الدفع غير مفعّلة حالياً.")

