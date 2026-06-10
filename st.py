import logging

players = [
    {
        "player_id": "T101",
        "name": "Faker",
        "market_value": 5000,
        "fan_tokens": 1500,     # Số token fan đã đầu tư
        "match_points": 0,      # Điểm thưởng tích lũy qua các trận
        "form_multiplier": 1.0  # Hệ số phong độ (Tối thiểu 0.5, tối đa 2.5)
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

logging.basicConfig(
    filename='fantasy_league.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logging.basicConfig(
    filename='fantasy_league.log',
    level=logging.WARNING,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logging.basicConfig(
    filename='fantasy_league.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def find_by_id(player_id):
    for index, player in enumerate(players):
        if player['player_id'] == player_id:
            return index
    return -1

def display_market():
    print('--- SÀN GIAO DỊCH TUYỂN THỦ ---')
    print('ID | Tên tuyển thủ | Giá trị thị trường | Fan Token | Điểm trận | Hệ số | Trạng thái đầu tư')
    print('------------------------------------------------------------------------------------------------')
    for player in players:
        if player['fan_tokens'] == 0:
            status = 'Chưa có người đầu tư'
        elif player['fan_tokens'] <= 1000:
            status = 'Đang thu hút'
        else:
            status = 'Tuyển thủ Hot'
        print(f'{player('player_id', 'None')} | {player('name', 'None')} | {player('market_value', 'None')} | {player('fan_tokens', 'None')} | {player('match_points', 'None')} | {player('form_multiplier', 'None')} | {status}')
    logging.info('User viewed the player market.')

def invest_tokens():
    print('--- ĐẦU TƯ FAN TOKEN ---')
    find_id = input('Nhập mã tuyển thủ: ').strip().upper()
    player_index = find_by_id(find_id)
    if player_index == -1:
        print('Không tìm thấy tuyển thủ!')
        logging.warning(f'Player {find_id} not found')
        return
    while True:
        add_tokens = input('Nhập số token muốn đầu tư: ')
        try:
            add_tokens = int(add_tokens)
            if add_tokens > 0:
                break
            print('Số token phải là số nguyên dương. Vui lòng nhập lại.')
        except:
            print('Số token phải là số nguyên dương. Vui lòng nhập lại.')
            logging.warning('Invalid token input while investing')
    players[player_index]['fan_tokens'] += add_tokens
    print(f'Thành công: Đã đầu tư {add_tokens} token vào tuyển thủ {players[player_index]['name']}.\nSố Fan Token hiện tại của {players[player_index]['name']}: {players[player_index]['fan_tokens']}')
    logging.info(f'Invested {add_tokens} tokens into {players[player_index]['name']}')

def withdraw_tokens():
    print('--- RÚT VỐN FAN TOKEN ---')
    find_id = input('Nhập mã tuyển thủ: ').strip().upper()
    player_index = find_by_id(find_id)
    if player_index == -1:
        print('Không tìm thấy tuyển thủ!')
        logging.warning(f'Player {find_id} not found')
        return
    while True:
        take_tokens = input('Nhập số token muốn rút: ')
        try:
            take_tokens = int(take_tokens)
            if 0 > take_tokens:
                print('Số token phải là số nguyên dương. Vui lòng nhập lại.')
            elif take_tokens > players[player_index]['fan_tokens']:
                print('Không thể rút. Số token muốn rút vượt quá số Fan Token hiện có.')
                logging.warning('Withdraw failed - Amount exceeds current fan tokens')
                break
            else:
                players[player_index]['fan_tokens'] -= take_tokens
                print(f'Thành công: Đã rút {take_tokens} token khỏi tuyển thủ {find_id}.\nPhí giao dịch 10%: {take_tokens * 0.1} token\nSố token thực nhận về ví: {take_tokens * 0.9} token')
                logging.info(f'Withdrawn {take_tokens} tokens from {find_id}. Actual received: {take_tokens * 0.9}')
                break
        except:
            print('Số token phải là số nguyên dương. Vui lòng nhập lại.')
            logging.warning('Invalid token input while investing')
    print(f'Fan Token còn lại của {players[player_index]['name']}: {players[player_index]['fan_tokens']}')

def update_form():
    print('--- CẬP NHẬT HỆ SỐ PHONG ĐỘ ---')
    find_id = input('Nhập mã tuyển thủ: ').strip().upper()
    player_index = find_by_id(find_id)
    if player_index == -1:
        print('Không tìm thấy tuyển thủ!')
        logging.warning(f'Player {find_id} not found')
        return
    while True:
        new_form = input('Nhập hệ số phong độ mới (0.5 - 2.5): ')
        try:
            new_form = float(new_form)
            if 0.5 <= new_form <= 2.5:
                players[player_index]['form_multiplier'] = new_form
                print(f'Thành công: Đã cập nhật hệ số phong độ cho {players[player_index]['name']}.\nHệ số mới: x{new_form}')
                logging.info(f'Updated form multiplier for {players[player_index]['player_id']} to {new_form}')
                break
            else:
                print('Hệ số phong độ chỉ được nằm trong khoảng 0.5 đến 2.5.')
        except:
            print('Hệ số phong độ phải là số thực. Vui lòng nhập lại.')

def calculate_match_points():
    print('--- CHẤM ĐIỂM SAU TRẬN ĐẤU ---')
    find_id = input('Nhập mã tuyển thủ: ').strip().upper()
    player_index = find_by_id(find_id)
    if player_index == -1:
        print('Không tìm thấy tuyển thủ!')
        logging.warning(f'Player {find_id} not found')
        return
    real_match_point = int(input('Nhập điểm gốc của trận đấu: '))
    players[player_index]['match_points'] += real_match_point * players[player_index]['form_multiplier']
    print(f'>> Tuyển thủ {players[player_index]['name']} nhận được {real_match_point * players[player_index]['form_multiplier']} điểm (Hệ số x{players[player_index]['form_multiplier']}).\nTổng điểm: {players[player_index]['match_points']}')
    logging.info(f'Added {real_match_point * players[player_index]['form_multiplier']} match points to {players[player_index]['player_id']}')

def main():
    while True:
        choice = input('''\n===== HỆ THỐNG RIKKEI ESPORTS FANTASY =====
1. Xem Sàn Giao Dịch Tuyển Thủ
2. Đầu tư Fan Token
3. Rút vốn (Hoàn trả Token)
4. Biến động phong độ (Cập nhật hệ số)
5. Chấm điểm sau trận đấu
6. Thoát hệ thống
================================================== 
Chọn chức năng (1-6): ''')
        match choice:
            case '1':
                if players:
                    display_market()
                else:
                    print('Sàn giao dịch hiện chưa có tuyển thủ nào.')
            case '2':
                if players:
                    invest_tokens()
                else:
                    print('Sàn giao dịch hiện chưa có tuyển thủ nào.')
            case '3':
                if players:
                    withdraw_tokens()
                else:
                    print('Sàn giao dịch hiện chưa có tuyển thủ nào.')
            case '4':
                if players:
                    update_form()
                else:
                    print('Sàn giao dịch hiện chưa có tuyển thủ nào.')
            case '5':
                if players:
                    calculate_match_points()
                else:
                    print('Sàn giao dịch hiện chưa có tuyển thủ nào.')
            case '6':
                print('Đóng hệ thống Rikkei Esports Fantasy.')
                logging.info('User exits Rikkei Esports Fantasy.')
                break
            case _:
                print('Lựa chọn không hợp lệ')
                logging.warning('Invalid menu choice selected')