class Backtracking:
    def __init__(self):
        self.result = []

    def solve(self, nums):
        self.backtracking(nums, [])
        return self.result

    def backtracking(self, nums, path):
        if len(path) == len(nums):
            self.result.append(path)
        for i in range(len(nums)):
            if nums[i] not in path:
                self.backtracking(nums, path + [nums[i]])

    def permutations(self, nums):
        self.result = []
        self.backtracking(nums, [])
        return self.result

class NQueens:
    def __init__(self):
        self.result = []

    def solve_n_queens(self, n):
        self.result = []
        self.solve(0, n, [])
        return self.result

    def solve(self, row, n, board):
        if row == n:
            self.result.append([''.join(row) for row in board])
        else:
            for col in range(n):
                if self.is_valid(row, col, n, board):
                    board[row][col] = 'Q'
                    self.solve(row + 1, n, board)
                    board[row][col] = '.'

    def is_valid(self, row, col, n, board):
        for i in range(row):
            if board[i][col] == 'Q':
                return False
            for j in range(n):
                if board[i][j] == 'Q' and abs(i - row) == abs(j - col):
                    return False
        return True

    def print_board(self, board):
        for row in board:
            print(' '.join(row))

bt = Backtracking()
print(bt.solve([1, 2, 3]))
nq = NQueens()
print(nq.solve_n_queens(4))

class Sudoku:
    def __init__(self):
        self.board = []

    def solve_sudoku(self, board):
        self.board = board
        if self.backtracking():
            return self.board
        else:
            return None

    def backtracking(self):
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    for num in range(1, 10):
                        if self.is_valid(i, j, num):
                            self.board[i][j] = num
                            if self.backtracking():
                                return True
                            self.board[i][j] = 0
                    return False
        return True

    def is_valid(self, row, col, num):
        for i in range(9):
            if self.board[row][i] == num:
                return False
        for i in range(9):
            if self.board[i][col] == num:
                return False
        start_row, start_col = row - row % 3, col - col % 3
        for i in range(3):
            for j in range(3):
                if self.board[i + start_row][j + start_col] == num:
                    return False
        return True

s = Sudoku()
board = [
    [5,3,0,0,7,0,0,0,0],
    [6,0,0,1,9,5,0,0,0],
    [0,9,8,0,0,0,0,6,0],
    [8,0,0,0,6,0,0,0,3],
    [4,0,0,8,0,3,0,0,1],
    [7,0,0,0,2,0,0,0,6],
    [0,6,0,0,0,0,2,8,0],
    [0,0,0,4,1,9,0,0,5],
    [0,0,0,0,8,0,0,7,9]
]
print(s.solve_sudoku(board))