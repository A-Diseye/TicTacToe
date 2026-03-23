class ticTacToeBot:
    def __init__(self, symbol):
        self.__symbol = symbol

    @property
    def getSymbol(self):
        return self.__symbol

    def make_move(self, game):
        possible_moves = []
        for i in range(1,10):
            if game.get_symbol(i) == " ":
                possible_moves.append(i)
        best_score = float('-inf')
        best_move = None
        for move in possible_moves:
            trial = game.copy_with_move(move, self.getSymbol)
            score = self.minimax(trial, 0)
            if score > best_score:
                best_score = score
                best_move = move
        return best_move
     
    
    def minimax(self, game, depth, maxing = True):
        opponent = "X" if self.getSymbol == "O" else "O"
        if game.winner(game.get_board, self.getSymbol):
            return 10 - depth
        elif game.winner(game.get_board, opponent):
            return depth - 10
        
        scores = []
        possible_moves = []

        for i in range(1,10):
            if game.get_symbol(i) == " ":
                possible_moves.append(i)
        if not possible_moves:
            return 0
        for move in possible_moves:
            trial = game.copy_with_move(move, self.getSymbol if maxing else opponent)
            scores.append(self.minimax(trial, depth + 1, not maxing))

        return max(scores) if maxing else min(scores)