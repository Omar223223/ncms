
import frappe
from frappe.model.document import Document

class InternetCardUpload(Document):

    def validate(self):
        self.calculate_total_card()
        self.calculate_total_amount()
        self.validate_required_fields()

    #---------------------------- دوال فرعية --------------------------------

    def calculate_total_card(self):
        """
        حساب عدد الكروت في الجدول الفرعي بشكل آمن
        """
        # تحقق من وجود الجدول الفرعي
        child_table_name = "cards"  # غير هذا الاسم إذا كان Table Field باسم آخر
        if hasattr(self, child_table_name) and getattr(self, child_table_name):
            total = len(getattr(self, child_table_name))
        else:
            total = 0

        self.total_card = total
        # frappe.msgprint(f"عدد الكروت في الجدول الفرعي: {total}")

 #--------------------------------------------------------------------------------


    def calculate_total_amount(self):
        """
        حساب مجموع أسعار البطاقات فقط
        """
        total = 0.0
        if self.cards:
            for card in self.cards:            
                total += float(card.price or 0)
        self.total_amount = total  # تحديث السعر الإجمالي داخل المستند
        print(self.total_amount)

#------------------------------------------------------



    def validate_required_fields(self):
        if not self.upload_date:
            frappe.throw("يجب ملء تاريخ رفع الملف ")
        if not self.upload_status:
            frappe.throw("يجب ملء حاله الرفع")
        if not self.uploaded_by:
            frappe.throw("يجب ملء اسم المستخدم الذي يريد الرفع")