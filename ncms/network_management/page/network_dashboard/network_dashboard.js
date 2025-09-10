frappe.pages['network-dashboard'].on_page_load = function(wrapper) {
    let page = frappe.ui.make_app_page({
        parent: wrapper,
        title: 'Network Dashboard',
        single_column: true
    });

	page.set_title('My Page')
	page.set_title_sub('Subtitle')
	page.set_indicator('Completed', 'green')
	
	page.add_menu_item('new', () => open_email_dialog())

	page.add_action_item('Delete', () => delete_item())

	page.add_inner_button('Update', () => update_posts())

	// add a dropdown button in a group
    page.add_inner_button('New Post', () => new_post(), 'Make')

    page.change_inner_button_type('Update', null, 'primary');

	page.change_inner_button_type('Delete', 'Actions', 'danger');


	let field = page.add_field({
    label: 'My Page',
    fieldtype: 'Select',
    fieldname: 'status',
    options: [
        'Open',
        'Closed',
        'Cancelled'
    ],
    change() {
        console.log(field.get_value());
    }
});












	






















  page.set_secondary_action('refresh', function() {
        frappe.msgprint('🚀 تم تنفيذ التحديث!');
    }, 'refresh');








	 // زر في الأعلى لتحديث البيانات
    page.set_primary_action('تحديث البيانات', function() {
        frappe.msgprint('🚀 تم تنفيذ التحديث!');
    }, 'refresh');

    $(page.body).html(`
        <div class="p-4">
            <h2>📡 لوحة تحكم الشبكة</h2>
            <p>مرحبًا بك في لوحة التحكم الخاصة بإدارة الشبكة.</p>

			<!-- زر مخصص -->
            <button class="btn btn-primary" id="custom-btn">اضغط هنا</button>
       
		
         <div class="form-group">
                <label>أدخل اسم الشبكة:</label>
                <input type="text" class="form-control" id="network-name" placeholder="مثال: شبكة يمن نت">
            </div>
            <button class="btn btn-success mt-2" id="save-network">💾 حفظ</button>		
		
		<!-- جدول عرض -->
            <h4 class="mt-4">📋 بيانات الشبكات</h4>
            <table class="table table-bordered" id="network-table">
                <thead>
                    <tr>
                        <th>الرقم</th>
                        <th>اسم الشبكة</th>
                    </tr>
                </thead>
                <tbody></tbody>
            </table>
		
          <div  class = 'aaa'>
		  <label>  enter your name                </label>
		  <input type="number" id="network-d" placeholder="name number" >
		  </div>

		  <button class= "btn btn-success mt-2" id= "number " >save</button>
		 
		  </div>

		
			</div>




    `);
     // حدث الضغط على الزر الأول
    $('#custom-btn').on('click', function() {
        frappe.msgprint('✅ تم الضغط على الزر!');
    });

    // حفظ الشبكة وإضافتها للجدول
    let counter = 1;
    $('#save-network').on('click', function() {
        const name = $('#network-name').val();
        if (!name) {
            frappe.msgprint('⚠️ الرجاء إدخال اسم الشبكة');
            return;
        }

        $('#network-table tbody').append(`
            <tr>
                <td>${counter++}</td>
                <td>${name}</td>
            </tr>
        `);
        $('#network-name').val('');
        frappe.show_alert('📡 تم إضافة الشبكة بنجاح');
    });

	
};

