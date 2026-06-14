"""
====================================================
PHÂN TÍCH THIẾT KẾ (CLEAN CODE & MODULAR DESIGN)
====================================================

1. Refactoring Plan

- Đặt tên biến và hàm theo chuẩn PEP8 (snake_case)
- Mỗi hàm chỉ thực hiện một nhiệm vụ duy nhất
  (Single Responsibility Principle)
- Viết Docstring cho tất cả các hàm
- Sử dụng Type Hinting
- Tách các logic dùng chung thành Helper Function

----------------------------------------------------

2. Logging Strategy

Tên file log:
    fantasy_league.log

Format:

%(asctime)s - %(levelname)s - %(message)s

Ví dụ:

2026-06-04 10:15:20,123 - INFO - User viewed the player market.

----------------------------------------------------

3. Helper Function

find_player_by_id(players, player_id)

Input:
    players
    player_id

Output:
    index của tuyển thủ

Nếu không tìm thấy:
    return -1

====================================================
"""

import logging

# ==================================================
# LOGGING CONFIG
# ==================================================

logging.basicConfig(
    filename="fantasy_league.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ==================================================
# DATA
# ==================================================

players = [
    {
        "player_id": "T101",
        "name": "Faker",
        "market_value": 5000,
        "fan_tokens": 1500,
        "match_points": 0,
        "form_multiplier": 1.0
    },
    {
        "player_id": "GEN01",
        "name": "Chovy",
        "market_value": 4800,
        "fan_tokens": 800,
        "match_points": 500,
        "form_multiplier": 1.2
    },
    {
        "player_id": "DRX01",
        "name": "Deft",
        "market_value": 3000,
        "fan_tokens": 0,
        "match_points": 0,
        "form_multiplier": 0.8
    }
]

# ==================================================
# HELPER FUNCTIONS
# ==================================================

def find_player_by_id(
    players: list,
    player_id: str
) -> int:
    """
    Tìm vị trí tuyển thủ.
    """

    for index, player in enumerate(players):

        if player.get(
            "player_id",
            ""
        ) == player_id:

            return index

    return -1


def calc_actual_withdrawal(
    withdraw_amount: int
) -> float:
    """
    Tính token thực nhận.
    """

    if withdraw_amount < 0:
        raise ValueError(
            "Withdraw amount cannot be negative"
        )

    return withdraw_amount * 0.9


# ==================================================
# FEATURE 1
# ==================================================

def display_market(
    players: list
) -> None:
    """
    Hiển thị sàn giao dịch.
    """

    if not players:

        print(
            "Sàn giao dịch hiện chưa có tuyển thủ nào."
        )

        return

    print(
        "\n--- SÀN GIAO DỊCH TUYỂN THỦ ---"
    )

    for player in players:

        fan_tokens = player.get(
            "fan_tokens",
            0
        )

        if fan_tokens == 0:
            investment_status = (
                "Chưa có người đầu tư"
            )

        elif fan_tokens <= 1000:
            investment_status = (
                "Đang thu hút"
            )

        else:
            investment_status = (
                "Tuyển thủ Hot"
            )

        print(
            f"{player.get('player_id','Unknown')} | "
            f"{player.get('name','Unknown')} | "
            f"{player.get('market_value',0)} | "
            f"{fan_tokens} | "
            f"{player.get('match_points',0)} | "
            f"{player.get('form_multiplier',1.0)} | "
            f"{investment_status}"
        )

    logging.info(
        "User viewed the player market."
    )


# ==================================================
# FEATURE 2
# ==================================================

def invest_tokens(
    players: list
) -> None:
    """
    Đầu tư token.
    """

    print(
        "\n--- ĐẦU TƯ FAN TOKEN ---"
    )

    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    index = find_player_by_id(
        players,
        player_id
    )

    if index == -1:

        print(
            "Không tìm thấy tuyển thủ!"
        )

        logging.warning(
            f"Invest failed - Player {player_id} not found"
        )

        return

    while True:

        try:

            token_amount = int(
                input(
                    "Nhập số token muốn đầu tư: "
                )
            )

            if token_amount <= 0:

                print(
                    "Số token phải là số nguyên dương. Vui lòng nhập lại."
                )

                continue

            break

        except ValueError:

            print(
                "Số token phải là số nguyên dương. Vui lòng nhập lại."
            )

            logging.warning(
                "Invalid token input while investing"
            )

    players[index]["fan_tokens"] += token_amount

    print(
        f"Thành công: Đã đầu tư {token_amount} token vào tuyển thủ {player_id}."
    )

    logging.info(
        f"Invested {token_amount} tokens into {player_id}"
    )


# ==================================================
# FEATURE 3
# ==================================================

def withdraw_tokens(
    players: list
) -> None:
    """
    Rút vốn.
    """

    print(
        "\n--- RÚT VỐN FAN TOKEN ---"
    )

    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    index = find_player_by_id(
        players,
        player_id
    )

    if index == -1:

        print(
            "Không tìm thấy tuyển thủ!"
        )

        return

    try:

        withdraw_amount = int(
            input(
                "Nhập số token muốn rút: "
            )
        )

        current_tokens = players[index]["fan_tokens"]

        if withdraw_amount > current_tokens:

            print(
                "Không thể rút. Số token muốn rút vượt quá số Fan Token hiện có."
            )

            logging.warning(
                "Withdraw failed - Amount exceeds current fan tokens"
            )

            return

        actual_received = (
            calc_actual_withdrawal(
                withdraw_amount
            )
        )

        players[index]["fan_tokens"] -= withdraw_amount

        print(
            f"Số token thực nhận về ví: {actual_received}"
        )

        logging.info(
            f"Withdrawn {withdraw_amount} tokens from {player_id}. Actual received: {actual_received}"
        )

    except ValueError:

        print(
            "Số token không hợp lệ."
        )


# ==================================================
# FEATURE 4
# ==================================================

def update_form(
    players: list
) -> None:
    """
    Cập nhật hệ số phong độ.
    """

    print(
        "\n--- CẬP NHẬT HỆ SỐ PHONG ĐỘ ---"
    )

    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    index = find_player_by_id(
        players,
        player_id
    )

    if index == -1:

        print(
            "Không tìm thấy tuyển thủ!"
        )

        return

    while True:

        try:

            multiplier = float(
                input(
                    "Nhập hệ số phong độ mới (0.5 - 2.5): "
                )
            )

            if multiplier < 0.5 or multiplier > 2.5:

                print(
                    "Hệ số phong độ chỉ được nằm trong khoảng 0.5 đến 2.5."
                )

                continue

            break

        except ValueError:

            print(
                "Hệ số phong độ phải là số thực. Vui lòng nhập lại."
            )

    players[index][
        "form_multiplier"
    ] = multiplier

    logging.info(
        f"Updated form multiplier for {player_id} to {multiplier}"
    )


# ==================================================
# FEATURE 5
# ==================================================

def calculate_match_points(
    players: list
) -> None:
    """
    Chấm điểm trận đấu.
    """

    print(
        "\n--- CHẤM ĐIỂM SAU TRẬN ĐẤU ---"
    )

    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    index = find_player_by_id(
        players,
        player_id
    )

    if index == -1:

        print(
            "Không tìm thấy tuyển thủ!"
        )

        return

    try:

        base_points = int(
            input(
                "Nhập điểm gốc của trận đấu: "
            )
        )

        earned_points = (
            base_points *
            players[index]["form_multiplier"]
        )

        players[index][
            "match_points"
        ] += earned_points

        print(
            f">> Tuyển thủ {players[index]['name']} nhận được {earned_points} điểm."
        )

        logging.info(
            f"Added {earned_points} match points to {player_id}"
        )

    except ValueError:

        print(
            "Điểm phải là số."
        )


# ==================================================
# MAIN
# ==================================================

if __name__ == "__main__":

    while True:

        print(
            "\n===== HỆ THỐNG RIKKEI ESPORTS FANTASY ====="
        )

        print(
            "1. Xem Sàn Giao Dịch Tuyển Thủ"
        )
        print(
            "2. Đầu tư Fan Token"
        )
        print(
            "3. Rút vốn (Hoàn trả Token)"
        )
        print(
            "4. Biến động phong độ"
        )
        print(
            "5. Chấm điểm sau trận đấu"
        )
        print(
            "6. Thoát hệ thống"
        )

        choice = input(
            "\nChọn chức năng (1-6): "
        )

        if choice == "1":
            display_market(players)

        elif choice == "2":
            invest_tokens(players)

        elif choice == "3":
            withdraw_tokens(players)

        elif choice == "4":
            update_form(players)

        elif choice == "5":
            calculate_match_points(players)

        elif choice == "6":

            logging.info(
                "Fantasy League system closed."
            )

            print(
                "Đóng hệ thống Rikkei Esports Fantasy."
            )

            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )