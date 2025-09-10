frappe.ui.form.on('Card Category', {
    // عند تحديث الصفحه وهو يعتبر من اساسيات الhooks js 
    refresh: function(frm) {
        // تعطيل زر الحفظ الافتراضي
        frm.disable_save();

        // إضافة زر مخصص للحفظ مع تأكيد
        frm.page.set_primary_action('حفظ مع تأكيد', function() {
            frappe.confirm(
                'هل أنت متأكد أنك تريد حفظ فئة البطاقة؟',
                function() {
                    frm.save().then(() => {
                        frappe.show_alert({
                            message: '✅ تم حفظ فئة البطاقة بنجاح', // يظهر لي هذه الرسالة تحت على اليمين عند الضغط على تأكيد
                            indicator: 'green'
                        });
                    });
                },
                function() {
                    frappe.msgprint('تم إلغاء الحفظ'); // عندما لا تريد الحفظ
                }
            );
        });


            if(frm.doc.category_name && frm.doc.category_type) {
                let message = `فئة '${frm.doc.category_name}' من نوع ${frm.doc.category_type}.`;
                frappe.show_alert({
                message: message,
                indicator: 'blue' // اللون، يمكن أن يكون 'green', 'red', 'orange'
            });
        }
    }
});
