

import frappe
from frappe.model.document import Document

class CardPurchase(Document):
    

   # ---------------------- دوال اساسية ------------------------
    def validate(self):
        self.calculate_total_amount()



   #---------------------------- دوال فرعية --------------------------------


   # حساب مجموع اسعار الكروت 
    def calculate_total_amount(self):
        """
        حساب مجموع أسعار البطاقات فقط
        """
        total = 0.0
        if self.purchased_cards:
            for card in self.purchased_cards:            
                total += float(card.price or 0)
        self.total_amount = total  # تحديث السعر الإجمالي داخل المستند
        print(self.total_amount)

  #----------------------------------------------------------------------------------
