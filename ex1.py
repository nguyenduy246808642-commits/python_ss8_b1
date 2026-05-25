username = ""
title = ""
description = ""
hashtags = []

while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT VIDEO TIKTOK =====")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát")

    choose = input("Nhập lựa chọn: ")

    if not choose.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choose = int(choose)

    if choose < 1 or choose > 5:
        print("Lựa chọn không hợp lệ")
        continue

    match choose:

        case 1:
            username = input("Nhập tên tài khoản: ")
            if username.strip() == "":
                print("Tên tài khoản không được rỗng")
                continue

            title = input("Nhập tiêu đề video: ")
            description = input("Nhập mô tả video: ")

            if description.strip() == "":
                print("Mô tả video không được rỗng")
                continue

            hashtag_input = input("Nhập hashtag cách nhau dấu phẩy: ")

            username = username.strip()
            title = title.strip().title()
            description = description.strip()

            hashtags = hashtag_input.split(",")

            for i in range(len(hashtags)):
                hashtags[i] = hashtags[i].strip()

            print("\n===== BÁO CÁO VIDEO =====")
            print(f"Tài khoản: {username}")
            print(f"Tiêu đề: {title}")
            print(f"Mô tả: {description}")
            print(f"Độ dài mô tả: {len(description)}")
            print(f"Số từ trong mô tả: {len(description.split())}")
            print(f"Hashtag: {hashtags}")
            print(f"Số lượng hashtag: {len(hashtags)}")
            print(f"Mô tả chữ thường: {description.lower()}")
            print(f"Mô tả chữ hoa: {description.upper()}")

        case 2:
            account = input("Nhập tên tài khoản TikTok: ")

            if account.strip() == "":
                print("Tên tài khoản không được rỗng")
                continue

            old_account = account
            account = "@" + account.strip().lower()

            print(f"Tài khoản ban đầu: {old_account}")
            print(f"Tài khoản chuẩn hóa: {account}")

        case 3:
            hashtag = input("Nhập hashtag cần kiểm tra: ").strip()

            if hashtag == "":
                print("Hashtag không được rỗng")

            elif hashtag[0] != "#":
                print("Hashtag phải bắt đầu bằng #")

            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")

            elif len(hashtag) < 2:
                print("Hashtag quá ngắn")

            else:
                valid = True

                for i in hashtag[1:]:
                    if not (i.isalnum() or i == "_"):
                        valid = False

                if valid:
                    print("Hashtag hợp lệ")
                    hashtags.append(hashtag)
                    print(hashtags)

                else:
                    print("Hashtag chứa ký tự không hợp lệ")

        case 4:

            if description == "":
                print("Chưa có mô tả video")
                continue

            old_word = input("Nhập từ khóa cần tìm: ")
            new_word = input("Nhập từ khóa thay thế: ")

            if old_word in description:

                count = description.count(old_word)
                new_description = description.replace(old_word, new_word)

                print("Mô tả sau thay thế:")
                print(new_description)
                print(f"Số lần xuất hiện: {count}")

            else:
                print("Không tìm thấy từ khóa")

        case 5:
            print("Thoát chương trình")
            break