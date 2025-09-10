


frappe.ui.form.on('Card Purchase', {

 //-----------------------------------------------------------------------------//

    refresh(frm) {
        // اعمل لي ضغطة زر ويعرض لي جدول واجهه داخله 
        frm.add_custom_button("📋 عرض البطاقات المتاحة", function () {
            const dialog = new frappe.ui.Dialog({

                title: 'تفاصيل البطاقات المتاحة',
                fields: [
                    {
                        label: 'الفئة',
                        fieldname: 'category',
                        fieldtype: 'Link',
                        options: 'Card Category',
                        reqd: true
                    }
                ],

                primary_action_label: 'عرض',
                primary_action(values) {
                    frappe.call({
                        method: "ncms.api.card_utils.get_available_cards",
                        args: {
                            category: values.category
                        },

                        callback(r) {
                            if (r.message && r.message.length > 0) {
                                let html = `<table class="table table-bordered">
                                    <thead>
                                        <tr>
                                            <th>🔑 كود الشبكة</th>
                                            <th>🌐  اسم الشبكة</th>
                                            <th>💰 السعر</th>
                                        </tr>
                                    </thead>
                                    <tbody>`;

                                r.message.forEach(card => {
                                    html += `<tr>
                                        <td>${card.card_code}</td>
                                        <td>${card.network}</td>
                                        <td>${card.price}</td>
                                    </tr>`;
                                });


                                html += `</tbody></table>`;
                                frappe.msgprint({
                                    title: `تفاصيل البطاقات المتاحة لفئة ${values.category}`,
                                    message: html,
                                    indicator: 'green',
                                    wide: true
                                });
                                

                            } else {
                                frappe.msgprint({
                                    title: 'لا توجد بطاقات متاحة',
                                    message: 'لم يتم العثور على بطاقات غير مستخدمة لهذه الفئة.',
                                    indicator: 'red'
                                });
                            }
                        }
                    });

                 // الخروج من الواجهه 
                    dialog.hide();
                }
            });

            dialog.show();
        });
    }

 //---------------------------------------------------------------------------------------------------------------------

});
