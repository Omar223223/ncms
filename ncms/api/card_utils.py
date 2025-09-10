import frappe

@frappe.whitelist()
def get_available_cards(category):
    cards = frappe.get_all('Internet Card',
        filters={
            'category': category,
            'is_used': 0
        },
        fields=['name', 'card_code', 'network', 'price']
    )
    return cards
