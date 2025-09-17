import math

# Game board initialization
class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.human = 'X'
        self.ai = 'O'

    def display(self):
        print("\nCurrent Board:")
        for i in range(3):
            row = self.board[i*3:(i+1)*3]
            print(" | ".join(row))
            if i < 2:
                print("---+---+---")

    def is_winner(self, player):
        wins = [
            [0,1,2], [3,4,5], [6,7,8],  # Rows
            [0,3,6], [1,4,7], [2,5,8],  # Columns
            [0,4,8], [2,4,6]            # Diagonals
        ]
        return any(all(self.board[i] == player for i in combo) for combo in wins)

    def is_draw(self):
        return all(cell != ' ' for cell in self.board)

    def available_moves(self):
        return [i for i, cell in enumerate(self.board) if cell == ' ']

    def make_move(self, index, player):
        self.board[index] = player

    def undo_move(self, index):
        self.board[index] = ' '

    def minimax(self, depth, maximizing, alpha, beta):
        if self.is_winner(self.ai):
            return 10 - depth
        if self.is_winner(self.human):
            return depth - 10
        if self.is_draw():
            return 0

        if maximizing:
            max_eval = -math.inf
            for move in self.available_moves():
                self.make_move(move, self.ai)
                eval = self.minimax(depth + 1, False, alpha, beta)
                self.undo_move(move)
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break
            return max_eval
        else:
            min_eval = math.inf
            for move in self.available_moves():
                self.make_move(move, self.human)
                eval = self.minimax(depth + 1, True, alpha, beta)
                self.undo_move(move)
                min_eval = min(min_eval, eval)
                beta = min(beta, eval)
                if beta <= alpha:
                    break
            return min_eval

    def get_best_move(self):
        best_score = -math.inf
        best_move = None
        for move in self.available_moves():
            self.make_move(move, self.ai)
            score = self.minimax(0, False, -math.inf, math.inf)
            self.undo_move(move)
            if score > best_score:
                best_score = score
                best_move = move
        return best_move

    def play_game(self):
        print("Welcome to Tic-Tac-Toe! You are 'X'. AI is 'O'.")
        self.display()

        while True:
            # Human move
            try:
                move = int(input("Choose your move (0-8): "))
                if move not in self.available_moves():
                    print("Invalid move. Try again.")
                    continue
                self.make_move(move, self.human)
            except ValueError:
                print("Please enter a valid number.")
                continue

            self.display()
            if self.is_winner(self.human):
                print("🎉 You win!")
                break
            if self.is_draw():
                print("🤝 It's a draw!")
                break

            # AI move
            ai_move = self.get_best_move()
            self.make_move(ai_move, self.ai)
            print(f"AI chooses position {ai_move}")
            self.display()

            if self.is_winner(self.ai):
                print("💻 AI wins! Better luck next time.")
                break
            if self.is_draw():
                print("🤝 It's a draw!")
                break

# Run the game
if __name__ == "__main__":
    game = TicTacToe()
    game.play_game()