frappe.ui.form.on('Internet Card', {


    refresh: function(frm) {
        // تعطيل زر الحفظ الافتراضي
        frm.disable_save();

        frm.page.set_primary_action('حفظ مع تأكيد', function() {

            // أولًا تحقق من صحة الحقول
            frappe.validated = true; // نفترض أن النموذج صالح
            frm.trigger('validate'); // هذا يستدعي أي دوال validate معرفة في Client Script

            // بعد التحقق من الحقول
            if (frappe.validated) {
                frappe.confirm(
                    'هل أنت متأكد أنك تريد حفظ هذه البطاقة؟',
                    function() {
                        frm.save(); // فقط إذا النموذج صالح
                    },
                    function() {
                        frappe.msgprint('تم إلغاء الحفظ');
                    }
                );
            } else {
                frappe.msgprint('❌ لا يمكن الحفظ، يرجى تعبئة الحقول المطلوبة');
            }

        });

        
    }
});


