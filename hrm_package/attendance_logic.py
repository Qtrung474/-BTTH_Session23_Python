def clock_in(records):
    emp_id = input("Nhập mã nhân viên: ")
    for emp in records:
        if emp["id"] == emp_id:
            print("Lỗi: Mã nhân viên đã tồn tại!")
            return

    name = input("Nhập tên nhân viên: ")
    time_in = input("Nhập giờ vào (HH:MM): ")

    new_record = {
        "id": emp_id,
        "name": name,
        "times": (time_in, None)
    }
    records.append(new_record)
    print(f"Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {time_in}!")

def clock_out(records):
    emp_id = input("Nhập mã nhân viên: ")
    time_out = input("Nhập giờ ra (HH:MM): ")

    for emp in records:
        if emp["id"] == emp_id:
            if emp["times"][1] is not None:
                print("Lỗi: Nhân viên đã chấm công ra rồi!")
                return
            time_in = emp["times"][0]
            emp["times"] = (time_in, time_out)
            print(f"Thành công: Đã ghi nhận {emp_id} chấm công ra lúc {time_out}!")
            return

    print("Lỗi: Không tìm thấy mã nhân viên!")