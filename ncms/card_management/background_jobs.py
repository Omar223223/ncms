import frappe

def process_internet_card(card_code):
    doc = frappe.get_doc("Internet Card", card_code)
    doc.status = "Available"
    doc.save()
    frappe.publish_progress(50, title="معالجة البطاقة", description="جاري التنفيذ")
    # ... أي معالجة إضافية ...
    doc.status = "Used"
    doc.save()
    frappe.publish_progress(100, title="معالجة البطاقة", description="تمت المعالجة")