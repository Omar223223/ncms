



frappe.ui.form.on('Internet Card Upload', {


    // قبل الحفظ
    before_save: function(frm) {
        // تحقق إذا كنا بالفعل عرضنا التأكيد
        if (!frm.confirmed_save) {
            frappe.validated = false; // يمنع الحفظ مؤقتًا

            frappe.confirm(
                'هل أنت متأكد أنك تريد حفظ بيانات رفع البطاقات؟',
                function() {
                    // وافق المستخدم - نحدد علامة، ثم نحفظ يدويًا
                    frm.confirmed_save = true;

                    // حفظ النموذج الآن
                    frm.save().then(() => {
                        frappe.show_alert({
                            message: '✅ تم حفظ بيانات البطاقات بنجاح',
                            indicator: 'green'
                        });
                        frm.confirmed_save = false; // إعادة التعيين
                    });
                },
                function() {
                    // رفض المستخدم
                    frappe.msgprint("❌ تم إلغاء الحفظ.");
                    frm.confirmed_save = false; // إعادة التعيين
                }
            );
        } else {
            // إعادة تعيين العلامة بعد الحفظ الفعلي
            frm.confirmed_save = false;
        }
    },

//-----------------------------------------------------------------------------------------------------------------------//


   after_save: function(frm) {
    
        // تجهيز تفاصيل الفئات كجدول
        let details = "";
        if (frm.doc.cards && frm.doc.cards.length > 0) {
            let category_map = {};

            frm.doc.cards.forEach(card => {
                if (!category_map[card.category]) {
                    category_map[card.category] = { count: 0, total: 0 };
                }
                category_map[card.category].count += 1;
                category_map[card.category].total += (card.price || 0);
            });

            details += `
                <table border="1" cellspacing="0" cellpadding="6" width="100%" style="border-collapse:collapse; text-align:center;">
                    <thead style="background:#000000; color:#fff;">
                        <tr>
                            <th>الفئة</th>
                            <th>عدد الكروت</th>
                            <th>اجمالي سعر الكروت</th>
                        </tr>
                    </thead>
                    <tbody>
            `;

            for (let cat in category_map) {
                details += `
                    <tr>
                        <td>${cat}</td>
                        <td>${category_map[cat].count}</td>
                        <td>${category_map[cat].total}</td>
                    </tr>
                `;
            }

            // صف الإجمالي
            details += `
                <tr style="font-weight:bold; background:#000000; color:#fff;">
                    <td> الإجمالي الكلي</td>
                    <td>${frm.doc.total_card}</td>
                    <td>${frm.doc.total_amount}</td>
                </tr>
            `;

            details += `</tbody></table>`;
        }

        // إنشاء Dialog
        let d = new frappe.ui.Dialog({
            title: '📊 تقرير رفع الكروت',
            fields: [
                {
                    fieldname: 'success',
                    fieldtype: 'HTML',
                    options: `
                        <div style="padding:10px; text-align:center">
                            <h3 style="color:green;">✅ تم رفع الكروت بنجاح</h3>
                            ${details}
                        </div>
                    `
                }
            ],
            primary_action_label: 'عرض التقرير كاملا',
            primary_action() {
                d.hide();
                // هنا نوجه المستخدم للتقرير
                frappe.set_route("query-report", "Internet Card Upload Report");
            }
            
        });

        d.show();
    }
});





