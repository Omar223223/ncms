

import frappe
from frappe.model.document import Document

class NetworkSettings(Document):

  # ---------------- دوال الحقول الاساسية -------------------- 

    def validate(self):
        self.validate_validtity_days()
        self.check_allow_excel_upload()


    def before_save(self):
        self.add_note_if_manual_recharge_disabled()


    # -------- دوال الحقول الفردية -----------------------------

    def validate_validtity_days(self):
        if self.validtity_days > 10:
            frappe.throw("الحد الاقصى لصلاحية الكرت يجب ان يكون 10  ")


    def check_allow_excel_upload(self):
        if not self.allow_excel_upload:
            frappe.throw("رفع الملفات غير مفعّل لهذه الشبكة.")  # يظهر لي رسالة انه غير مفعله يجب تفعيله


    def add_note_if_manual_recharge_disabled(self):
        if not self.allow_manual_recharge:
            frappe.msgprint("الشحن اليدوي غير مفعّل لهذه الشبكة.")

   
