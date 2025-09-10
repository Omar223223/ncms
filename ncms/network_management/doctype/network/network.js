frappe.ui.form.on('Network', {

//----------------------------------------------------------------------------//


validate: function(frm) {
        if (frm.doc.is_active && !frm.doc.__confirmed) {
            frappe.validated = false;  // يمنع الحفظ مؤقتًا

            frappe.confirm(
                'هل أنت متأكد أنك تريد حفظ شبكة مفعّلة؟',
                function () {
                    // المؤكد
                    frm.doc.__confirmed = true;

                    // حفظ النموذج مباشرة والتحقق من النجاح
                    frm.save().then(() => {
                        // التحقق إذا لم يحدث خطأ أثناء الحفظ
                        if (!frm.doc.__unsaved) {
                            frappe.show_alert({
                                message: '✅ تم حفظ الشبكة بنجاح',
                                indicator: 'green'
                            });
                        }
                        frm.doc.__confirmed = false; // إعادة التعيين للمرات القادمة
                    }).catch(() => {
                        // إذا حدث خطأ أثناء الحفظ (مثل تكرار الكود)
                        frm.doc.__confirmed = false;
                    });
                },
                function () {
                    frappe.msgprint('تم إلغاء الحفظ');
                    frm.doc.__confirmed = false;
                }
            );
        } else {
            frm.doc.__confirmed = false;
        }
    },


//------------------------------------------------------------------------//



// اذا اخترت worldwide يختفي حقل اسمه region ويظهر رسالة 
    network_type: function(frm) { 
        if(frm.doc.network_type === 'worldwide') {
            frm.toggle_display('region', false);
            frappe.show_alert({
                message: '🌍 تم إخفاء حقل المنطقة لأن نوع الشبكة عالمي',
                indicator: 'yellow'
            });
        } else {
            // بعد تغيير من worldwide الى اي شى ثاني
            frm.toggle_display('region', true);
            frappe.show_alert({
                message: '📍 تم إظهار حقل المنطقة',
                indicator: 'blue'
            });
        }
    },


    onload: function(frm) {
        let network_name = frm.doc.network_name || frm.doc.company_name || "الشبكة";

        if (frm.doc.__islocal) {
            // يظهر لي اسم الشبكه الجديدة
            frappe.show_alert({
                message: `"مرحبًا بك في انشاء ${network_name}"`,
                indicator: 'green'
            });
        } else {
            // يظهر لك اسم الشبكه الي تعدل لها 
            frappe.show_alert({
                message: `"مرحبًا بك في تعديل ${network_name}"`,
                indicator: 'blue'
            });
        }
    }



});
