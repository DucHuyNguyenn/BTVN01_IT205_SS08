while True:
    print("\n===== QUẢN LÝ VIDEO =====")
    print("1. Chuẩn hóa thông tin video")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        username = input("Nhập vào tên tài khoản: ")
        video_title = input("Nhập vào tiêu đề video: ")
        video_description = input("Nhập vào mô tả video: ")
        hashtags = input(
            "Nhập vào danh sách hashtag. Mỗi hashtag cách nhau bởi dấu ',': "
        )

        print(f"Tên tài khoản: {username.strip()}")
        print(f"Tiêu đề video: {video_title.strip().title()}")
        print(f"Mô tả video: {video_description.strip()}")

        print(f"Độ dài mô tả video: {len(video_description)}")

        # Đếm số từ
        print(f"Số lượng từ: {len(video_description.split())}")

        # Loại bỏ dấu câu
        new_video_description = video_description

        specific_character = "!?{}()-_=+.,;:"

        for character in specific_character:
            new_video_description = new_video_description.replace(character, " ")

        while "  " in new_video_description:
            new_video_description = new_video_description.replace("  ", " ")

        print(
            f"Số lượng từ sau chuẩn hóa: {len(new_video_description.split())}"
        )

        # Đếm hashtag
        new_hashtags = hashtags.replace(",", " ")

        while "  " in new_hashtags:
            new_hashtags = new_hashtags.replace("  ", " ")

        print(f"Số lượng hashtag: {len(new_hashtags.split())}")

        print(f"Mô tả chữ thường: {video_description.lower()}")
        print(f"Mô tả chữ hoa: {video_description.upper()}")

    elif choice == "2":
        username = input("Nhập tên tài khoản: ")

        print(f"Tên tài khoản ban đầu: {username}")

        new_username = "@" + username.strip().replace(" ", "")

        print(f"Tên tài khoản sau chuẩn hóa: {new_username}")

    elif choice == "3":
        hashtag = input("Nhập hashtag: ").strip()

        if hashtag == "":
            print("Hashtag không được rỗng")

        elif hashtag[0] != "#":
            print("Hashtag phải bắt đầu bằng ký tự #")

        elif len(hashtag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")

        else:
            hop_le = True

            for char in hashtag:
                if char == " ":
                    print("Hashtag không được chứa khoảng trắng")
                    hop_le = False
                    break

            if hop_le:
                for char in hashtag[1:]:
                    if not (char.isalnum() or char == "_"):
                        print(
                            "Hashtag chỉ được chứa chữ cái, chữ số hoặc dấu gạch dưới (_)"
                        )
                        hop_le = False
                        break

            if hop_le:
                print("Hashtag hợp lệ")

    elif choice == "4":
        description = input("Nhập mô tả video: ")

        find_keyword = input("Nhập từ khóa cần tìm: ").strip()
        replace_keyword = input("Nhập từ khóa thay thế: ").strip()

        if find_keyword in description:
            so_lan = description.count(find_keyword)

            new_description = description.replace(
                find_keyword,
                replace_keyword
            )

            print("Mô tả sau khi thay thế:")
            print(new_description)

            print(f"Số lần xuất hiện: {so_lan}")

        else:
            print("Không tìm thấy từ khóa trong mô tả.")

    elif choice == "5":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ!")