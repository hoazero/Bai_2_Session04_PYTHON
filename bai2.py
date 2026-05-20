# Phân tích:
# - Chạy vòng lặp cố định đúng 7 ngày (từ Ngày 1 đến Ngày 7).
# - Tính tổng doanh thu, doanh thu trung bình cả tuần.
# - Đếm số ngày đạt mục tiêu doanh thu tối thiểu từ 5,000,000 VND.

total_revenue = 0
target_achieved_days = 0
TOTAL_DAYS = 7 

for day in range(1, TOTAL_DAYS + 1):
    daily_revenue = int(input(f"Nhập doanh thu Ngày {day}: "))
    total_revenue += daily_revenue
    
    if daily_revenue >= 5000000:
        target_achieved_days += 1

average_revenue = total_revenue / TOTAL_DAYS

print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {total_revenue} VND")
print(f"Doanh thu trung bình mỗi ngày: {average_revenue} VND")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {target_achieved_days} ngày")