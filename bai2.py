playlist = []

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ DANH SÁCH PHÁT =====")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và Trích xuất danh sách")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if choice == "1":

        print("\n1. Thêm vào cuối danh sách")
        print("2. Chèn vào vị trí bất kỳ")

        sub_choice = input("Lựa chọn: ").strip()

        if sub_choice == "1":

            song_name = input("Nhập tên bài hát: ").strip()

            playlist.append(song_name)

            print("Đã thêm bài hát thành công.")
            print("Số lượng bài hát hiện tại:",len(playlist))

        elif sub_choice == "2":

            song_name = input("Nhập tên bài hát: ").strip()

            try:
                position = int(input("Nhập vị trí cần chèn: "))

                if position < 1 or position > len(playlist) + 1:
                    print("Vị trí không hợp lệ.")

                else:
                    playlist.insert(position - 1,song_name)

                    print("Đã thêm bài hát thành công.")
                    print("Số lượng bài hát hiện tại:",len(playlist))

            except:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

    elif choice == "2":

        if len(playlist) == 0:

            print(
                "Danh sách phát hiện đang trống!"
            )

        else:

            print("\n===== DANH SÁCH PHÁT =====")

            for i in range(len(playlist)):
                print(f"{i + 1}. {playlist[i]}")

    elif choice == "3":

        if len(playlist) == 0:

            print("Danh sách phát hiện đang trống!")

        else:

            print("\n1. Xóa theo tên")
            print("2. Xóa theo vị trí")

            sub_choice = input("Lựa chọn: ").strip()

            if sub_choice == "1":

                song_name = input("Nhập tên bài hát: ").strip()

                if song_name in playlist:
                    playlist.remove(song_name)
                    print(f"Đã xóa bài hát {song_name} khỏi danh sách.")

                else:
                    print("Không tìm thấy bài hát trong danh sách phát.")

            elif sub_choice == "2":

                try:
                    position = int(input("Nhập vị trí cần xóa: "))

                    if position < 1 or position > len(playlist):
                        print("Vị trí không hợp lệ.")

                    else:
                        deleted_song = playlist.pop(position - 1)

                        print(f"Đã xóa bài hát {deleted_song} khỏi danh sách.")

                except:
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

    elif choice == "4":
        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")

        else:
            print("\n1. Sắp xếp A-Z")
            print("2. Nghe thử 3 bài đầu")

            sub_choice = input("Lựa chọn: ").strip()

            if sub_choice == "1":
                playlist.sort()
                print("\nDanh sách sau khi sắp xếp:")

                for i in range(len(playlist)):
                    print(f"{i + 1}. {playlist[i]}")

            elif sub_choice == "2":
                print("\n===== 3 BÀI HÁT ĐẦU =====")
                preview_list = playlist[:3]

                for i in range(len(preview_list)):
                    print(f"{i + 1}. {preview_list[i]}")

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")