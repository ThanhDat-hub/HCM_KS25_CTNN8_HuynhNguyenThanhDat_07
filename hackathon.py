transactions=[]

def add_transaction(transactions):
   id = input("nhập mã id: ").strip().upper()
   if id:
    print("mã id không được để trống")
   content = input("nhập nội dung giao dịch: ")
   if content:
     print("nội dung không được để trống")
     
 

while True:
    print("""
     ======================================
          QUẢN LÝ DANH SÁCH GIAO DỊCH
     1.Hiển thị nhật ký giao dịch
     2.Ghi nhận giao dịch mới
     3.Cập nhật chứng từ giao dịch
     4.Xóa giao dịch lỗi
     5.Tìm kiếm giao dịch
     6.Thống kê tổng dòng tiền
     7.Phân loại quy mô tự động
     8.Thoát chương trình
     ======================================          
    """)
    try:
       choice = int(input("nhập lựa chọn: "))
    except ValueError:
        print("vui lòng chọn từ (1-8)")
        continue
    match choice:
        case 1:
          print("")
        case 2:
          add_transaction(transactions)
        case 3:
          print("")
        case 4:
          print("")
        case 5:
          print("")
        case 6:
          print("")
        case 7:
          print("")
        case 8:
          print("thoát chương trình")
          break
        case _:
          print("vui lòng chọn từ (1-8)")