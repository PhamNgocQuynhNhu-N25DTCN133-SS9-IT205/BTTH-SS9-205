branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ")
    
    if not choice.isdigit():
        print("[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!")
        continue
        
    choice_num = int(choice)
    
    if choice_num < 1 or choice_num > 4:
        print("[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!")
        continue
        
    if choice_num == 1:
        print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")
        print(f"{'STT':<5}{'Tên Chi Nhánh':<25}{'Doanh Thu (VNĐ)':<20}{'Trạng Thái':<15}")
        print("-" * 65)
        
        for i in range(len(branch_names)):
            status = "Đạt"
            if target_achieved[i] == False:
                status = "Không Đạt"
                
            print(f"{i+1:<5}{branch_names[i]:<25}{daily_revenues[i]:<20,}{status:<15}")
            
        print("-" * 65)
        total_revenue = sum(daily_revenues)
        print(f"Tổng doanh thu toàn hệ thống: {total_revenue:,} VNĐ")
        
    elif choice_num == 2:
        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)
        
        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)
        
        print("\n--- THỐNG KÊ DOANH THU CAO NHẤT / THẤP NHẤT ---")
        print(f"Chi nhánh cao nhất: {branch_names[max_index]} ({max_revenue:,} VNĐ)")
        print(f"Chi nhánh thấp nhất: {branch_names[min_index]} ({min_revenue:,} VNĐ)")
        
    elif choice_num == 3:
        failed_branches = []
        
        for i in range(len(target_achieved)):
            if target_achieved[i] == False:
                failed_branches.append(branch_names[i])
                
        print("\n--- DANH SÁCH CƠ SỞ KÉM (KHÔNG ĐẠT CHỈ TIÊU) ---")
        print(failed_branches)
        
    elif choice_num == 4:
        print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break