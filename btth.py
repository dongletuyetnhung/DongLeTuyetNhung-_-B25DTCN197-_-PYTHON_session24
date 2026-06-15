class Drink :
    def __init__(self, code, name, price):
        self. code = code 
        self. name = name
        self.__price = price
        self. is_available = True
    @property
    def price(self) :
        return self.__price
    def toggle_available(self):
        self.is_available = not self.is_available
menu = [
    Drink("CF01", "cà phê sữa", 35000),
    Drink("TS01", "trà sữa matcha", 45000),
    Drink("TD01", "Trà Đào cam sả", 40000)
]

def read_menu() :
    print("------ DANH SÁCH ĐỒ UỐNG -----")
    print(f"{"mã món":<10}| {"tên món":<20}| {"giá bán":<15}| trạng thái")
    print("------------------------------------------------------------")
    for rikkei in menu :
        if rikkei.is_available == True :
            status = "đang bán"
        else :
            status = "ngừng bán"
        print(f"{rikkei.code:<10}| {rikkei.name:<20}| {rikkei.price:<15}| {status}")
def create_menu() :
    while True :
        new_id = input("nhập mã món: ")
        flag = False
        for rikkei in menu :
            if rikkei. code == new_id :
                flag = True
                print("mã món đã tồn tại, vui lòng nhập mã khác!")
                continue
        if flag == False :
            break
    
    new_name = input("nhập tên món: ")
   
    while True :
        new_price = int(input("nhập giá món: "))
        flag = False
        for rikkei in menu :
            if new_price < 0 :
                flag = True
                print("giá bán không hợp lệ, vui lòng nhập giá bán khác!")
                continue
        if flag == False :
            break
    new_menu = Drink(new_id, new_name, new_price)
    menu.append(new_menu)
    print(f"THÀNH CÔNG: đã thêm món {new_name} vào thực đơn")
        
def update_menu() :
    while True :
        update_id = input("nhập mã món cần cập nhật: ") 
        flag = False 
        for rikkei in menu :
            if update_id == rikkei.code :
                flag = True 
                rikkei.toggle_available()
                if rikkei.is_available :
                    status = "ngừng bán"
                else :
                    status = "đang bán"
                print(f"đã cập nhật trạng thái món {update_id}")
                print(f"trạng thái hiện tại: {status}")
                break
            
        if flag :
            break
        else :
            print("không tìm thấy món có mã này!")
            
            

def main() :
    while True :
        choice = input("""
        === HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===
        1. xem danh sách đồ uống
        2. thêm đồ uống mới
        3. cập nhật trạng thái kinh doanh
        4. thoát chương trình
        chọn chức năng(1-4):  """)
        
        if choice == "1" :
            read_menu()
        if choice == "2" :
            create_menu()
        if choice == "3" :
            update_menu()
        if choice == "4" :
            print("thoát chương trình")
            break
main()
    