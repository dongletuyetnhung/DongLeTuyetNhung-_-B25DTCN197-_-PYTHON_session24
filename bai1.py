class CoffeeOrder:
    # Class Attribute
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    # Property chỉ cho đọc
    @property
    def total_amount(self):
        return self.__total_amount

    # Thêm món
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Tính tiền sau VAT
    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    # Class Method cập nhật VAT toàn hệ thống
    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate
            
# Tạo hóa đơn
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Gọi món
order_table1.add_item(50000)
order_table2.add_item(30000)

# Nhân viên cố tình sửa tiền
order_table1.total_amount = 0

# Cập nhật VAT toàn hệ thống
CoffeeOrder.update_vat_rate(0.08)

print(f"Tổng tiền Bàn 1: {order_table1.total_amount} VNĐ")
print(f"Tổng tiền sau VAT Bàn 1: {order_table1.calculate_final_bill()} VNĐ")

print(f"VAT Bàn 1: {order_table1.vat_rate}")
print(f"VAT Bàn 2: {order_table2.vat_rate}")