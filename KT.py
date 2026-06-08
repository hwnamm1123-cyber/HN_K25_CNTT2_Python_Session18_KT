# Khởi tạo tập dữ liệu cầu thủ ban đầu phục vụ chạy demo
players = [
    {'id': 'CT007', 'name': 'Nguyen Quang Hai', 'matches': 10, 'goals': 5, 'assists': 4, 'score': 33, 'rank': 'Trụ cột đội bóng'},
    {'id': 'CT010', 'name': 'Nguyen Van Toan', 'matches': 12, 'goals': 2, 'assists': 6, 'score': 30, 'rank': 'Trụ cột đội bóng'}
]

def calculate_performance_score(matches, goals, assists):
    return (matches * 1) + (goals * 3) + (assists * 2)

def evaluate_form_rank(score):
    if score < 15:
        return "Cần thanh lý / Cho mượn"
    elif score < 30:
        return "Dự bị chiến lược"
    elif score < 50:
        return "Trụ cột đội bóng"
    else:
        return "Ngôi sao đẳng cấp"

def print_player_row(player):
    print(f"{player['id']:<10} | {player['name']:<22} | {str(player['matches']):<8} | {str(player['goals']):<9} | {str(player['assists']):<9} | {str(player['score']):<14} | {player['rank']}")

def show_players(player_list):
    if not player_list:
        print("\n[Thông báo]: Hiện tại câu lạc bộ không có cầu thủ nào trong danh sách.")
        return

    print("\n" + "=" * 90)
    print("                     DANH SÁCH CẦU THỦ CÂU LẠC BỘ BÓNG ĐÁ     ")
    print("=" * 90)
    print(f"{'MÃ CT':<10} | {'HỌ VÀ TÊN':<22} | {'SỐ TRẬN':<8} | {'BÀN THẮNG':<9} | {'KIẾN TẠO':<9} | {'DIỂM HIỆU SUẤT':<14} | {'PHÂN LOẠI PHONG ĐỘ'}")
    print("-" * 90)
    for player in player_list:
        print_player_row(player)
    print("=" * 90)

def get_valid_integer(prompt, min_val=0, max_val=None):
    while True:
        try:
            value = int(input(prompt).strip())
            if value < min_val:
                print(f"[Lỗi]: Giá trị nhập vào không được nhỏ hơn {min_val}!")
                continue
            if max_val is not None and value > max_val:
                print(f"[Lỗi]: Giá trị nhập vào không được vượt quá {max_val}!")
                continue
            return value
        except ValueError:
            print("[Lỗi]: Vui lòng nhập vào một số nguyên hợp lệ!")

def add_player(player_list):
    print("\n--- TIẾP NHẬN CẦU THỦ MỚI ---")
    player_id = input("Nhập mã cầu thủ (Ví dụ: CT001): ").strip().upper()
    if not player_id:
        print("[Lỗi]: Mã cầu thủ không được phép để trống!")
        return

    for player in player_list:
        if player['id'] == player_id:
            print("[Lỗi]: Mã cầu thủ này đã tồn tại trong hệ thống!")
            return

    name = input("Nhập họ và tên cầu thủ: ").strip()
    if not name:
        print("[Lỗi]: Họ và tên cầu thủ không được phép để trống!")
        return

    matches = get_valid_integer("Nhập số trận thi đấu (0-50): ", 0, 50)
    goals = get_valid_integer("Nhập số bàn thắng ghi được: ", 0)
    assists = get_valid_integer("Nhập số đường kiến tạo: ", 0)

    score = calculate_performance_score(matches, goals, assists)
    rank = evaluate_form_rank(score)

    new_player = {
        'id': player_id,
        'name': name,
        'matches': matches,
        'goals': goals,
        'assists': assists,
        'score': score,
        'rank': rank
    }
    player_list.append(new_player)
    print(f"[Thành công]: Đã thêm cầu thủ {name} ({player_id}) vào hệ thống.")

def update_player(player_list):
    print("\n--- CẬP NHẬT THÔNG TIN VÀ CHỈ SỐ ---")
    if not player_list:
        print("[Lỗi]: Danh sách trống, không có cầu thủ để cập nhật.")
        return

    player_id = input("Nhập mã cầu thủ cần cập nhật: ").strip().upper()
    target_player = None
    for player in player_list:
        if player['id'] == player_id:
            target_player = player
            break

    if not target_player:
        print(f"[Lỗi]: Không tìm thấy cầu thủ nào có mã {player_id}!")
        return

    print(f"Tìm thấy cầu thủ: {target_player['name']}")
    print(f"Chỉ số cũ -> Trận: {target_player['matches']} | Bàn thắng: {target_player['goals']} | Kiến tạo: {target_player['assists']}")

    matches = get_valid_integer("Nhập số trận thi đấu mới (0-50): ", 0, 50)
    goals = get_valid_integer("Nhập số bàn thắng mới: ", 0)
    assists = get_valid_integer("Nhập số kiến tạo mới: ", 0)

    score = calculate_performance_score(matches, goals, assists)
    rank = evaluate_form_rank(score)

    target_player['matches'] = matches
    target_player['goals'] = goals
    target_player['assists'] = assists
    target_player['score'] = score
    target_player['rank'] = rank
    print(f"[Thành công]: Cập nhật thông tin cầu thủ {target_player['name']} hoàn tất!")

def delete_player(player_list):
    print("\n--- XÓA CẦU THỦ (THANH LÝ HỢP ĐỒNG) ---")
    if not player_list:
        print("[Lỗi]: Danh sách trống, không có cầu thủ để xóa.")
        return

    player_id = input("Nhập mã cầu thủ cần xóa: ").strip().upper()
    target_index = -1
    for index, player in enumerate(player_list):
        if player['id'] == player_id:
            target_index = index
            break

    if target_index == -1:
        print(f"[Lỗi]: Không tìm thấy cầu thủ nào có mã {player_id}!")
        return

    confirm = input(f"Bạn có chắc muốn xóa cầu thủ {player_list[target_index]['name']} khỏi danh sách không? (Y/N): ").strip().lower()
    if confirm == 'y':
        removed_player = player_list.pop(target_index)
        print(f"[Thành công]: Đã xóa cầu thủ {removed_player['name']} khỏi hệ thống.")
    else:
        print("[Thông báo]: Đã hủy thao tác xóa cầu thủ.")

def search_player(player_list):
    print("\n--- TÌM KIẾM THÔNG TIN CẦU THỦ ---")
    if not player_list:
        print("[Lỗi]: Danh sách trống, không thể thực hiện tìm kiếm.")
        return

    keyword = input("Nhập mã cầu thủ (chính xác) hoặc tên cầu thủ (gần đúng): ").strip()
    if not keyword:
        print("[Lỗi]: Từ khóa tìm kiếm không được để trống!")
        return

    results = []
    keyword_lower = keyword.lower()
    for player in player_list:
        if player['id'] == keyword.upper() or keyword_lower in player['name'].lower():
            results.append(player)

    if not results:
        print(f"[Thông báo]: Không tìm thấy cầu thủ nào khớp với từ khóa '{keyword}'.")
    else:
        print(f"\n[Kết quả]: Tìm thấy {len(results)} cầu thủ phù hợp:")
        print(f"{'MÃ CT':<10} | {'HỌ VÀ TÊN':<22} | {'SỐ TRẬN':<8} | {'BÀN THẮNG':<9} | {'KIẾN TẠO':<9} | {'DIỂM HIỆU SUẤT':<14} | {'PHÂN LOẠI PHONG ĐỘ'}")
        print("-" * 90)
        for player in results:
            print_player_row(player)

def show_statistics(player_list):
    print("\n--- THỐNG KÊ PHÂN LOẠI PHONG ĐỘ ---")
    star_count = 0
    core_count = 0
    sub_count = 0
    release_count = 0

    for player in player_list:
        if player['rank'] == "Ngôi sao đẳng cấp":
            star_count += 1
        elif player['rank'] == "Trụ cột đội bóng":
            core_count += 1
        elif player['rank'] == "Dự bị chiến lược":
            sub_count += 1
        elif player['rank'] == "Cần thanh lý / Cho mượn":
            release_count += 1

    print(f"+ Số lượng Ngôi sao đẳng cấp : {star_count} cầu thủ")
    print(f"+ Số lượng Trụ cột đội bóng  : {core_count} cầu thủ")
    print(f"+ Số lượng Dự bị chiến lược   : {sub_count} cầu thủ")
    print(f"+ Số lượng Cần thanh lý       : {release_count} cầu thủ")
    print(f"Tổng số nhân sự đội hình     : {len(player_list)} cầu thủ")

def main():
    while True:
        print("\n=================================================")
        print("      HỆ THỐNG QUẢN LÝ CẦU THỦ & PHONG ĐỘ        ")
        print("=================================================")
        print("1. Hiển thị danh sách cầu thủ")
        print("2. Tiếp nhận cầu thủ mới")
        print("3. Cập nhật thông tin và chỉ số")
        print("4. Xóa cầu thủ (Thanh lý hợp đồng)")
        print("5. Tìm kiếm thông quan mã hoặc tên")
        print("6. Thống kê phân loại phong độ")
        print("7. Thoát chương trình")
        print("=================================================")
        
        choice = input("Mời chọn chức năng (1-7): ").strip()
        
        if not choice:
            print("[Lỗi]: Lựa chọn không được để trống. Vui lòng nhập số từ 1 đến 7!")
            continue

        match choice:
            case '1':
                show_players(players)
            case '2':
                add_patient = add_player(players)
            case '3':
                update_player(players)
            case '4':
                delete_player(players)
            case '5':
                search_player(players)
            case '6':
                show_statistics(players)
            case '7':
                print("\nCảm ơn ban huấn luyện đã sử dụng hệ thống!")
                print("[Chương trình kết thúc an toàn]")
                break
            case _:
                print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập chính xác số từ 1 đến 7!")
