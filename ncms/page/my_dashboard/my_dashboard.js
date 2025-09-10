frappe.pages['my-dashboard'].on_page_load = function(wrapper) {
    let page = frappe.ui.make_app_page({
        parent: wrapper,
        title: 'لوحة تحكم الكروت',
        single_column: true
    });

    $(page.body).html('<h2>مرحباً بك في لوحة تحكم NCMS</h2>');

    page.add_inner_button('تحديث الكروت', () => {
        frappe.msgprint('جاري التحديث...');
    });
};

