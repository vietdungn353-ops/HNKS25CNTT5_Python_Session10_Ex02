list_song = []

while True:
    choice = input("""
            MENU QUẢN LÝ DANH SÁCH PHÁT
            1. Thêm bài hát vào danh sách phát
            2. Xem danh sách phát
            3. Xóa bài hát khỏi danh sách
            4. Sắp xếp và trích xuất danh sách
            5. Thoát chương trình

            Nhập Lựa chọn của bạn: """)
    if choice.isdigit():
        choice = int(choice)
        match choice: 
            case 1: 
                choice = input("""THÊM BÀI HÁT
                            1. Thêm vào cuối danh sách
                            2. Chèn vào vị trí cụ thể
                            Nhập Lựa chọn: """)
                if choice.isdigit():
                    choice = int(choice)
                    name_song = input("Nhập tên bài hát: ")
                    match choice:
                        case 1:
                            list_song.append(name_song)
                        case 2:
                            while True:
                                choice = int(input("Nhập vị trí muốn thêm: "))
                                if choice < 1 or choice > len(list_song) + 1:
                                    print("Vị trí không hợp lệ")
                                else:
                                    list_song.insert(choice - 1, name_song)
                                    break
                    print("Thêm bài hát thành công")
                else:
                    print("Hãy nhập số nguyên dương")
            
            case 2:
                if len(list_song) == 0:
                    print("Danh sách hiện đang trống")
                else:
                    print("--- DANH SÁCH PHÁT ---")
                    for index, name in enumerate(list_song, start=1):
                        print(f"{index}. {name}")                
                    print(f"Tổng số bài hát: {len(list_song)}")

            case 3:
                if len(list_song) == 0:
                    print("Danh sách hiện đang trống")
                else:
                    while True:
                        choice = input("""
                            --- XÓA BAI HÁT
                            1. Xóa theo tên bài hát
                            2. Xóa theo số thứ tự
                            Nhập Lựa chọn: """)
                        if choice.isdigit():
                            found = True
                            choice = int(choice)
                            match choice:
                                case 1:
                                    name_song = input("Hãy nhập tên bài hát: ")
                                    for name in list_song:
                                        if name == name_song:
                                            list_song.remove(name)
                                            print("Xóa thành công")
                                            found = False
                                            break
                                    if found:
                                        print("Tên không tồn tại")
                                
                                case 2:
                                    while True:
                                        choice = int(input("Nhập vị trí muốn xóa: "))
                                        if choice < 1 or choice > len(list_song):
                                            print("Vị trí không hợp lệ")
                                        else:
                                            list_song.pop(choice - 1)
                                            print("Xóa thành công")
                                            break
                                
                                case _:
                                    print("Lựa chọn không hợp lệ")
            
            case 4:
                choice = input("""
                        SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH
                        1. Sắp xếp danh sách phát theo bảng chữ cái A-Z
                        2. Hiển thị 3 bài hát đầu tiên
                        Nhập Lựa chọn: """)
                    
                if choice.isdigit():
                    choice = int(choice)
                    match choice:
                        case 1:
                            print("Danh sách bài hát đã sắp xếp:")
                            check_list = list_song.sorted(list_song)
                            for index, name in enumerate(check_list, start=1):
                                print(f"{index}. {name}")
                        case 2:
                            for i in range(min(3, len(list_song))):
                                print(f"{i+1}. {list_song[i]}")
                        case _:
                            print("Lựa chọn không hợp lệ")
                else:
                    print("Dữ liệu không hợp lệ")

            case 5:
                print("Kết thúc chương trình")
                break
            case _:
                print("Hãy nhập số từ (1-5)")
    else:
        print("Hãy nhập số nguyên")