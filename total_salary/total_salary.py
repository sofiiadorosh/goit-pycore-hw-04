def total_salary(path):
    try:
        total_developer_salary = 0
        count = 0

        with open(path, "r", encoding="utf-8") as fh:
            for line in fh:
                if not (clean_line := line.strip()):
                    continue

                salary = int(clean_line.split(",")[1])
                total_developer_salary += salary
                count += 1

        if not count:
            return 0, 0

        average_developer_salary = total_developer_salary // count
        return total_developer_salary, average_developer_salary

    except FileNotFoundError:
        print("File not found")
        return 0, 0

    except (IndexError, ValueError):
        print("File format is incorrect")
        return 0, 0

total, average = total_salary("developer_month_salary.txt")
print(f"Загальна сума заробітної плати: {total}")
print(f"Середня заробітна плата: {average}")