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
                print("Hashtag chỉ được chứa chữ cái, chữ số hoặc dấu gạch dưới (_)")
                hop_le = False
                break

    if hop_le:
        print("Hashtag hợp lệ")