from datetime import datetime

def evaluate_flex_time(records):
    time_format = "%H:%M"
    limit_in = datetime.strptime("10:00", time_format)

    for emp in records:
        emp_id = emp["id"]
        time_in_str = emp["times"][0]
        time_out_str = emp["times"][1]

        if time_out_str is None:
            continue

        time_in = datetime.strptime(time_in_str, time_format)
        time_out = datetime.strptime(time_out_str, time_format)

        if time_in > limit_in:
            print(f"{emp_id} - Vi phạm: Đến muộn quá 90 phút.")
            continue

        time_diff = time_out - time_in
        hours_worked = time_diff.total_seconds() / 3600

        if hours_worked < 9:
            print(f"{emp_id} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
        else:
            print(f"{emp_id} - Hợp lệ: Hoàn thành ca làm việc.")