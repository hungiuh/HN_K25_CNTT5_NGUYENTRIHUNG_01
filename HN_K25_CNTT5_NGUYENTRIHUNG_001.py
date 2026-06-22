#HN_K25_CNTT5_NGUYENTRIHUNG_001
class Player:
    def __init__(self, id, name, speed_score, technique_score, goal_score):
        self.id = id
        self.name = name
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score
        self.average_score = 0.0
        self.performance_type = ""
        self.calculate_average()
        self.classify_performance()

    def calculate_average(self):
        score = (self.speed_score * 0.3) + (self.technique_score * 0.4) + (self.goal_score * 0.3)
        self.average_score = round(score, 2)

    def classify_performance(self):
        if self.average_score < 5.0:
            self.performance_type = "Dự bị yếu"
        elif self.average_score < 6.5:
            self.performance_type = "Trung bình"
        elif self.average_score < 8.0:
            self.performance_type = "Tốt"
        else:
            self.performance_type = "Ngôi sao"


class PlayerManager:
    def __init__(self):
        self.players = [
            Player("CT001", "Nguyễn Sun Light", 8.5, 9.0, 8.0),
            Player("CT002", "Meet Siu", 6.5, 7.0, 6.0),
            Player("CT003", "Nguyễn Trí Hùng", 9.0, 9.0, 9.0),
            Player("CR007", "Rô Lan Đô", 2.0, 1.0, 1.0 ),
            Player("CT011", "Đỗ Mi Xi", 0.2, 0, 0)
        ]

    def get_valid_score(self, prompt):
        while True:
            try:
                score = float(input(prompt))
                if 0 <= score <= 10:
                    return score
                print("Điểm phải nằm trong khoảng từ 0 =<= 10")
            except ValueError:
                print("Dữ liệu nhập vào phải là số!")

    def get_non_empty_string(self, prompt, error_msg):
        while True:
            value = input(prompt).strip()
            if value:
                return value
            print(error_msg)

    def check_id(self):
        nhap = input("Nhập mã cầu thủ: ").strip().upper()
        for i, player in enumerate(self.players):
            if nhap == player.id.upper():
                return True, nhap, i
        return False, nhap, -1

    def search_by_name(self):
        keyword = input("Nhập từ khóa tìm kiếm: ").strip().lower()
        if not keyword:
            print("Không được bỏ trống")
            return

        found = False
        for player in self.players:
            if keyword in player.name.lower():
                if not found:
                    self.print_table_header()
                    found = True
                self.print_player_row(player)
        if not found:
            print("Không tìm thấy cầu thủ")

    def is_id_exists(self, player_id):
        for player in self.players:
            if player.id.lower() == player_id.lower():
                return True
        return False

    def add_player(self):
        while True:
            player_id = self.get_non_empty_string("Nhập mã cầu thủ: ", "Mã cầu thủ không bỏ trống")
            if self.is_id_exists(player_id):
                print("Mã cầu thủ đã tồn tại")
            else:
                break
        name = self.get_non_empty_string("Nhập họ tên cầu thủ: ", "Họ tên cầu thủ không bỏ trống")
        speed_score = self.get_valid_score("Nhập điểm tốc độ: ")
        technique_score = self.get_valid_score("Nhập điểm kỹ thuật: ")
        goal_score = self.get_valid_score("Nhập điểm ghi bàn: ")

        new_player = Player(player_id, name, speed_score, technique_score, goal_score)
        self.players.append(new_player)
        print("Thêm cầu thủ thành công")

    def print_table_header(self):
        print(f"{'Mã CT':<12} | {'Họ và tên':<25} | {'Tốc độ':<10} | {'Kỹ thuật':<10} | {'Ghi bàn':<10} | {'Phong độ':<10} | {'Phân loại':<12}")
        print("-" * 105)

    def print_player_row(self, p):
        print(f"{p.id:<12} | {p.name:<25} | {p.speed_score:<10.1f} | {p.technique_score:<10.1f} | {p.goal_score:<10.1f} | {p.average_score:<10.2f} | {p.performance_type:<12}")

    def show_all(self):
        if not self.players:
            print("Danh sách cầu thủ trống")
            return
        self.print_table_header()
        for player in self.players:
            self.print_player_row(player)

    def update_player(self):
        id_info = self.check_id()
        if not id_info[0]:
            print("Không tìm thấy cầu thủ cần cập nhật")
            return

        target_player = self.players[id_info[2]]
        print(f"Cập nhật thông tin cho cầu thủ: {target_player.name} ({target_player.id})")
        target_player.speed_score = self.get_valid_score("Nhập điểm tốc độ mới: ")
        target_player.technique_score = self.get_valid_score("Nhập điểm kỹ thuật mới: ")
        target_player.goal_score = self.get_valid_score("Nhập điểm ghi bàn mới: ")

        target_player.calculate_average()
        target_player.classify_performance()
        print("Cập nhật cầu thủ thành công")

    def delete_player(self):
        id_info = self.check_id()
        if not id_info[0]:
            print("Không tìm thấy cầu thủ")
            return

        target_player = self.players[id_info[2]]
        confirm = input(f"Bạn có chắc muốn xóa cầu thủ {target_player.name} không (Y/N): ").strip().lower()
        if confirm in ['y']:
            self.players.remove(target_player)
            print("Xóa cầu thủ thành công")
        else:
            print("Đã huỷ")

    def search_player(self):
        while True:
            match input("""Chon chuc nang
    1. Tìm chính xác bằng ID
    2. Tìm bằng tên
    3. Thoát
    Chọn: """):
                case "1":
                    id_info = self.check_id()
                    if id_info[0]:
                        self.print_table_header()
                        self.print_player_row(self.players[id_info[2]])
                    else:
                        print("Không tìm thấy")
                case "2":
                    self.search_by_name()
                case "3":
                    return
                case _:
                    print("Nhập lỗi")



    def display_menu(self):
        return input("""================ MENU ================
    1. Hiển thị danh sách cầu thủ
    2. Thêm cầu thủ mới
    3. Cập nhật thông tin cầu thủ
    4. Xóa cầu thủ
    5. Tìm kiếm cầu thủ
    6. Thoát
    =====================================
    Nhập lựa chọn của bạn: """).strip()


def main():
    manager = PlayerManager()
    while True:
        match manager.display_menu():
            case '1':
                manager.show_all()
            case '2':
                manager.add_player()
            case '3':
                manager.update_player()
            case '4':
                manager.delete_player()
            case '5':
                manager.search_player()
            case '6':
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý cầu thủ bóng đá!")
                break
            case _:
                print("Lựa chọn không hợp lệ")


main()