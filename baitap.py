qty_laptop = 0
qty_phone= 0
qty_tablet = 0
while True:
 print("1:Xem báo cáo tồn kho")
 print("2:Thục hiện nhập kho")
 print("3:Thực hiện xuất kho")
 print("4:Cảnh báo tồn kho thấp")
 print("5:Thoát chương trình")
 inventory = int(input("Nhập lựa chọn của bạn"))

 if inventory >=6:
     print("Lỗi,vui lòng nhập lại")
 if inventory ==5:
     break
 match inventory:
     case 1:
         print("Số lượng laptop hiện có là:",qty_laptop)
         print("Số lượng phone hiện có là:",qty_phone)
         print("Số lượng tablet hiện có là:",qty_tablet)
         
            