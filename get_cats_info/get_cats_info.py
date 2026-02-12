def get_cats_info(path):
    try:
        cats_info_array = []

        with open(path, "r", encoding="utf-8") as fh:
            for line in fh:
                if not (clean_line := line.strip()):
                    continue

                cat_id, name, age = clean_line.split(",")
                cats_info_dict = {
                    "id": cat_id,
                    "name": name,
                    "age": age
                }

                cats_info_array.append(cats_info_dict)

        return cats_info_array

    except FileNotFoundError:
        print("File not found")
        return []

    except (IndexError, ValueError):
        print("File format is incorrect")
        return []

cats_info = get_cats_info("cats.txt")
print(cats_info)
