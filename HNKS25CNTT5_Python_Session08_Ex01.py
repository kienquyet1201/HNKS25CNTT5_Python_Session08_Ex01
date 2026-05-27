
username = ""
title = ""
description = ""
hashtag_list = []

while True:

    print("""
+================================================+
|         HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK       |
+================================================+
| 1. Nhập và phân tích thông tin video           |
| 2. Chuẩn hóa tên tài khoản                     |
| 3. Kiểm tra tính hợp lệ của hashtag            |
| 4. Tìm kiếm và thay thế từ khóa trong mô tả    |
| 5. Thoát chương trình                          |
+================================================+
""")

    choice = int(input("Mời bạn chọn chức năng (1-5): "))

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    match choice:
        case 1:

            print(" NHẬP THÔNG TIN VIDEO ")

            username = input("Nhập tên tài khoản: ").strip()
            if username == "":
                print("Tên tài khoản không được rỗng")
                continue

            title = input("Nhập tiêu đề video: ").strip()
            description = input("Nhập mô tả video: ").strip()

            if description == "":
                print("Mô tả video không được rỗng\n")
                continue

            hashtags = input("Nhập danh sách hashtag (cách nhau bằng dấu phẩy): ")

            clean_title = title.title()
            description_length = len(description)
            word_count = len(description.split())
            hashtag_list = []
            hashtag_items = hashtags.split(",")

            for item in hashtag_items:
                item = item.strip()
                if item != "":
                    hashtag_list.append(item)
            hashtag_count = len(hashtag_list)

            print(" BÁO CÁO THỐNG KÊ ")
            print(f"Tên tài khoản: {username}")
            print(f"Tiêu đề video: {clean_title}")
            print(f"Mô tả video: {description}")
            print(f"Độ dài mô tả: {description_length}")
            print(f"Số lượng từ trong mô tả: {word_count}")
            print(f"Danh sách hashtag: {hashtag_list}")
            print(f"Số lượng hashtag: {hashtag_count}")
            print(f"Mô tả chữ thường: {description.lower()}")
            print(f"Mô tả chữ hoa: {description.upper()}")
            print()
        case 2:
            print("\n===== CHUẨN HÓA TÀI KHOẢN =====")
            raw_username = input("Nhập tên tài khoản: ").strip()

            if raw_username == "":
                print("Tên tài khoản không được rỗng\n")
                continue

            normalized_username = raw_username.lower()
            if not normalized_username.startswith("@"):
                normalized_username = "@" + normalized_username
            print(f"Tài khoản ban đầu: {raw_username}")
            print(f"Tài khoản chuẩn hóa: {normalized_username}\n")

        
        case 3:
            print("\n KIỂM TRA HASHTAG ")
            hashtag = input("Nhập hashtag: ").strip()
            # Kiểm tra rỗng
            if hashtag == "":
                print("Hashtag không được rỗng")

            # Kiểm tra bắt đầu #
            elif not hashtag.startswith("#"):
                print("Hashtag phải bắt đầu bằng ký tự #")

            # Kiểm tra độ dài
            elif len(hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")

            # Kiểm tra khoảng trắng
            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")

            else:
                is_valid = True
                for char in hashtag[1:]:
                    if not (char.isalnum() or char == "_"):
                        is_valid = False

                if is_valid:
                    print("Hashtag hợp lệ")
                    hashtag_list.append(hashtag)
                    print("Đã thêm hashtag vào danh sách")

                else:
                    print("Hashtag chỉ được chứa chữ cái, số hoặc dấu gạch dưới")

        case 4:
            print("TÌM KIẾM VÀ THAY THẾ ")
            if description == "":
                print("Chưa có mô tả video\n")
                continue
            
            find_word = input("Nhập từ khóa cần tìm: ").strip()
            replace_word = input("Nhập từ khóa thay thế: ").strip()
            
            if find_word.lower() in description.lower():
                count_word = description.lower().count(find_word.lower())
                new_description = description.replace( find_word, replace_word)
                
                print("Mô tả sau khi thay thế:")
                print(new_description)
                print(f"Số lần xuất hiện: {count_word}")
            else:
                print("Không tìm thấy từ khóa trong mô tả")
        case 5:
            print("Thoát chương trình")
            break