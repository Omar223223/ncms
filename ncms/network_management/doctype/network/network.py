import frappe
from frappe.model.document import Document

class Network(Document):

    def validate(self):

        # ---------------- دوال اساسية -------------------
        self.validate_required_fields()
        self.validate_network_code_unique()
        


    # ----------------------- دوال خاصة ---------------------------
    def validate_required_fields(self):
        if not self.network_name:
            frappe.throw("يجب ملء اسم الشبكة")
        if not self.network_code:
            frappe.throw("يجب ملء كود الشبكة")
        if not self.owner_user:
            frappe.throw("يجب ادخال اسم المستخدم ")   
        if not self.region:
            frappe.throw("يجب ادخال اسم المنطقة")    
        if self.is_active == 0:
            frappe.throw("لا يمكن حفظ الشبكة وهي غير مفعلة اولا و يرجى تفعيلها اولا")


     # -------------- دوال خاصة ---------------------------------
    def validate_network_code_unique(self):
        if frappe.db.exists("Network", {"network_code": self.network_code, "name": ["!=", self.name]}):
            frappe.throw(f"⚠️ الكود '{self.network_code}' مستخدم بالفعل")


   

