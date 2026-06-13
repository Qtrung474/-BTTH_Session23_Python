from tabulate import tabulate

def display_records(records):
    table_data = []
    for emp in records:
        emp_id = emp["id"]
        name = emp["name"]
        time_in = emp["times"][0]
        time_out = emp["times"][1] if emp["times"][1] is not None else "[Đang làm việc]"
        table_data.append([emp_id, name, time_in, time_out])

    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    print("\n--- BẢNG CHẤM CÔNG ---")
    print(tabulate(table_data, headers=headers, tablefmt="simple"))