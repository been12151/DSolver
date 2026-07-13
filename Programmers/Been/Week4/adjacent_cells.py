def solution(board, h, w):
    count = 0
    len_board = len(board)
    dx = [0, 1, 0, -1]
    dy = [1, 0, -1, 0]
    for i in range(4):
        h_check = h + dx[i]
        w_check = w + dy[i]
        if 0 <= h_check < len_board and 0 <= w_check < len_board:
            if board[h][w] == board[h_check][w_check]:
                count += 1
        
    
    return count