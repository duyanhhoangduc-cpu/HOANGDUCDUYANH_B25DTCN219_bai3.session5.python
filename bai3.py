room_count = int(input("Nhập số lượng phòng học: "))
if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for room in range(1, room_count + 1):
        print(f"\nPhòng học {room}")
        rows = int(input("Nhập số hàng ghế: "))
        cols = int(input("Nhập số ghế mỗi hàng: "))
        if rows <= 0 or cols <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        if rows > 10 or cols > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
        for i in range(rows):
            for j in range(cols):
                print("*", end="")
            print()
#  Dùng vòng lặp lồng nhau để in sơ đồ ghế bằng dấu *


