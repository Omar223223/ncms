


import frappe
from frappe.model.document import Document


class InternetCard(Document):

    def validate(self):
        self.validate_card_code_unique()
        self.validate_required_fields()




    def validate_required_fields(self):
        errors = []

        # التحقق من الحقول المطلوبة
        if not self.card_code:
            errors.append("حقل كود الكرت فارغ")

        if not self.card_password:
            errors.append("حقل باسورد الكرت فارغ")

        if not self.category:
            errors.append("حقل الفئة فارغ")

        if not self.network:
            errors.append("حقل الشبكة فارغ")

        # إذا وجد أخطاء، أوقف الحفظ وأظهر الرسائل جميعًا
        if errors:
            frappe.throw("<br>".join(errors))








          # -------------- دوال خاصة ---------------------------------
    def validate_card_code_unique(self):
        if frappe.db.exists("Internet Card", {"card_code": self.card_code, "name": ["!=", self.name]}):
            frappe.throw(f"⚠️ الكود '{self.card_code}' مستخدم بالفعل")




