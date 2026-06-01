description = "Python là ngôn ngữ lập trình phổ biến. Python dễ học và Python rất mạnh."

find_keyword = input("Nhập từ khóa cần tìm: ").strip()
replace_keyword = input("Nhập từ khóa thay thế: ").strip()

if find_keyword in description:
    so_lan = description.count(find_keyword)

    new_description = description.replace(find_keyword, replace_keyword)

    print("Mô tả sau khi thay thế:")
    print(new_description)

    print(f"Số lần xuất hiện: {so_lan}")
else:
    print("Không tìm thấy từ khóa trong mô tả.")