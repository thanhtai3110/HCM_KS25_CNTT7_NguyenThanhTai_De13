def validate_input(promp, input_type = "str"):
    while True:
        user_input = input(promp)
        if not user_input:
            print("Dữ liệu không được để trống") 
            continue
        if input_type == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Dữ liệu phải là số nguyên dương")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ")
                continue
        if input_type == "quantity":
            try:
                val = int(user_input)
                if val <=0 or val >= 100000:
                    print("Số lượng phải từ 0 - 100000")
                    continue
                return val
            except ValueError:
                print("Dữ liệu không hợp lệ")
                continue
        return user_input

class InventoryItem:
    def __init__(self,id,name,category,quantity,unit_price,storage_fee):
        self.id = id
        self.name = name
        self.category = category
        self.quantity = quantity
        self.unit_price = unit_price
        self.storage_fee = storage_fee
        self.total_inventory_value = 0
        self.inventory_type = ""
        self.caculate_inventory_value()
        self.inventory_type = self.classify_inventory()

    def caculate_inventory_value(self):
        self.total_inventory_value = self.quantity * self.unit_price + self.storage_fee

    def classify_inventory(self):
        if self.total_inventory_value < 5000000:
            return "Thấp"
        if self.total_inventory_value < 20000000:
            return "Trung bình"
        if self.total_inventory_value < 50000000:
            return "Cao"
        else:
            return "Rất cao"

class InventoryManager:
    def __init__(self):
        self.items = []
    
    def check_id(self,id):
        for item in self.items:
            if item.id.upper() == id.upper():
                return item
        return None
    def show_items(self):
        if not self.items:
            print("Danh sách trống")
            return
        
        print(f'{"Mã hàng hóa":>10}'
              f'{"Tên hàng hóa":>20}'
              f'{"Danh mục":>10}'
              f'{"Số lượng tồn kho":>20}'
              f'{"Đơn giá nhập":>20}'
              f'{"Chi phí lưu kho":>20}'
              f'{"Tổng giá trị tồn kho":>15}'
              f'{"Phân loại tồn kho":>16}'
              )
        for item in self.items:
            print(f"{item.id :>10}"
                  f"{item.name :>20}"
                  f"{item.category :>10}"
                  f"{item.quantity :>20}"
                  f"{item.unit_price :>20}"
                  f"{item.storage_fee :>20}"
                  f"{item.total_inventory_value :>10}"
                  f"{item.inventory_type :>10}"
                  )

    def add_items(self):
        while True:
            id_input = validate_input("Nhập mã hàng: ")
            if self.check_id(id_input):
                print("Mã hàng bị trùng")
                continue
            name = validate_input("Nhập tên hàng: ")
            category = validate_input("Danh mục hàng hóa: ")
            quantity = validate_input("Số lượng tồn kho: ","quantity")
            unit_price = validate_input("Đơn giá: ","int")
            storage_fee = validate_input("Chi phí lưu kho: ","int")
            it = InventoryItem(id_input,name,category,quantity,unit_price,storage_fee)
            self.items.append(it)
            print("Thêm thành công")
            break

    def update_items(self):
        if not self.items:
            print("Danh sách trống")
            return
        id_update = validate_input("Nhập mã hàng cần cập nhật: ")
        item = self.check_id(id_update)
        if item:
            new_quantity = validate_input("Số lượng tồn kho: ","quantity")
            new_unit_price = validate_input("Đơn giá: ","int")
            new_storage_fee = validate_input("Chi phí lưu kho: ","int")

            item.quantity = new_quantity
            item.unit_price = new_unit_price
            item.storage_fee = new_storage_fee
            item.caculate_inventory_value()
            item.inventory_type = item.classify_inventory()
            print("Cập nhật thành công")
        else:
            print("Không tìm thấy hàng hóa cần cập nhật")
            return

    def delete_items(self):
        if not self.items:
            print("Danh sách trống")
            return
        id_delete = validate_input("Nhập mã hàng cần xóa: ")
        item = self.check_id(id_delete)
        if item:
            confirm = input("Bạn có chắc chắn xóa hàng này không? (Y/N): ")
            if confirm == "Y" or confirm == "y":
                self.items.remove(item)
                print("Xóa hàng công đơn hàng")
            elif confirm == "N" or confirm == "n":
                print("Hủy thao tác")
            else:
                print("Lựa chọn không hợp lệ")
        else:
            print("Không tìm thấy hàng cần xóa")
            return

    def find_items(self,key):
        flag = False
        for item in self.items:
            if key.lower() in item.name.lower():
                print("="*70)
                print(f"Mã đơn hàng: {item.id}")
                print(f"Tên hàng: {item.name}")
                print(f"Danh mục: {item.category}")
                print(f"số lượng: {item.quantity}")
                print(f"Đơn giá: {item.unit_price}")
                print(f"Chi phí lưu kho: {item.storage_fee}")
                print(f"Tổng giá trị tồn kho: {item.total_inventory_value}")
                print(f"Phân loại: {item.inventory_type}")
                flag = True
        if flag == False:
            print("Không tìm thấy hàng hóa phù hợp")
            return
def menu():
    print("""
=================== MENU ===================
1. Hiển thị danh sách hàng hóa
2. Thêm hàng hóa mới
3. Cập nhật hàng hóa
4. Xóa hàng hóa
5. Tìm kiếm hàng hóa
6. Thoát
============================================
""")

def main():
    manager = InventoryManager()
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ")
        match(choice):
            case "1":
                manager.show_items()
            case "2":
                manager.add_items()
            case "3":
                manager.update_items()
            case "4":
                manager.delete_items()
            case "5":
                if not manager.items:
                    print("Danh sách trống")
                key = validate_input("Nhập từ khóa muốn tìm: ")
                manager.find_items(key)
            case "6":
                print("Đã thoát chương trình....")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập lại")

if __name__ == "__main__":
    main()