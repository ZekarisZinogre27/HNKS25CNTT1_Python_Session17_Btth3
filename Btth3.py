import itertools
teams_list = []
match_schedule = []

def main_menu():
    while True:
        print("============= ESPORTS MATCHMAKER =============")
        print("1. Nhập danh sách Đội tuyển")
        print("2. Tạo lịch thi đấu (Combinations)")
        print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
        print("4. Đóng hệ thống")
        print("==============================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            teams_list = Choice1()
            match_schedule = []
        elif choice == "2":
            match_schedule = Choice2(teams_list)
        elif choice == "3":
            Choice3(match_schedule)
        elif choice == "4":
            print("Thoát chương trình. Tạm biệt.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 4.")

def Choice1() -> list:
    print("--- NHẬP DANH SÁCH ---")
    raw_input = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    processed_teams = [team.strip().upper() for team in raw_input.split(",")]
    processed_teams = [team for team in processed_teams if team]
    unique_teams = []
    for team in processed_teams:
        if team not in unique_teams:
            unique_teams.append(team)
    print(f"Đã ghi nhận {len(unique_teams)} đội: {unique_teams}")
    return unique_teams


def Choice2(teams_list: list) -> list:
    if len(teams_list) < 2:
        print("[Lỗi] Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return []
    print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    matches_pool = itertools.combinations(teams_list, 2)
    match_schedule = [f"{team_a} vs {team_b}" for team_a, team_b in matches_pool]
    for index, match in enumerate(match_schedule, start=1):
        print(f"{index}. {match}")

    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")
    return match_schedule


def Choice3(match_schedule: list) -> None:
    if not match_schedule:
        print("[Lỗi] Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return
    print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    for index, match in enumerate(match_schedule, start=1):
        team_a, team_b = match.split(" vs ")
        match_no = f"{index}"
        code_a = f"{team_a[0:3]}"
        code_b = f"{team_b[0:3]}"
        match_id = f"M{match_no}-{code_a}-{code_b}"
        print(f"Trận {index} ({match}) -> ID: {match_id}")

main_menu()