from ticTacToeBot import ticTacToeBot
import random

class Game:
    def __init__(self, num_players):
        self.__board = [[" "," "," "],
            [" "," "," "], 
            [" "," "," "]]
        self.__board_positions = {1: (0,0), 2: (0,1), 3: (0,2),
                        4: (1,0), 5: (1,1), 6: (1,2),
                        7: (2,0), 8: (2,1), 9: (2,2)}
        self.__numPlayers = num_players
        self.__turn = 0
        self.__bot = None

    def run_game(self):
        player1 = input("Player 1, choose X or O: ")
        if (player1 == "X"):
            player2 = "O"
        else:
            player1 = "O"
            player2 = "X"
        self.setBot(ticTacToeBot(player2)) 
        players = [player1, player2]
        last_played = players[0]
        while (not Game.winner(self.get_board, last_played)):
            last_played = players[self.getTurn % 2]
            print("last played: " + last_played)
            pos = 0
            next_turn = True
            while (next_turn):
                pos = self.move_calls(self.getTurn)
                print("pos: " + str(pos))
                if (pos<1 or pos>9):
                    print("Invalid position, try again.")
                if (self.get_symbol(pos) != " "):
                    print("Position already taken, try again.")
                else:
                    next_turn = False
            self.make_move(pos, last_played)
            self.updateTurn()
            self.print_board()
        if not Game.tie(self.get_board):
            print("Player " + str((self.getTurn-1)%2 + 1) + " wins!")
        else:
            print("It's a tie!")
        again = input("Play again? (y/n): ")
        if (again == "y"):
            new_game = Game(self.getNumPlayers)
            new_game.run_game()
        
    @property
    def get_board(self):
        return self.__board

    @property
    def getNumPlayers(self):
        return self.__numPlayers
    
    @property
    def getTurn(self):
        return self.__turn
    
    def updateTurn(self):
        self.__turn += 1
    
    def get_board_positions(self, pos):
        return self.__board_positions[pos]
    
    def get_symbol(self, pos):
        # no property: accepts pos parameter
        return self.__board[self.__board_positions[pos][0]][self.__board_positions[pos][1]]

    def make_move(self, pos, symbol):
        self.__board[self.__board_positions[pos][0]][self.__board_positions[pos][1]] = symbol

    def setBot(self, bot):
        self.__bot = bot

    def copy(self):
        new_game = Game(self.__numPlayers)
        new_game.__board = [row.copy() for row in self.__board]
        new_game.__turn = self.__turn
        return new_game

    def copy_with_move(self, pos, symbol):
        new_game = self.copy()
        new_game.make_move(pos, symbol)
        return new_game

    def move_calls(self, turn):
        if (self.getNumPlayers == 1):
            if (turn % 2 == 0):
                pos = input("Player 1, choose a position (1-9): ")
            else:
                pos = self.__bot.make_move(self)
            pos = int(pos)
        else:
            pos = Game.get_move_coop(turn)
        return pos
    
    @staticmethod
    def winner(board, last_played):
        for i in range(3):
            if (board[i][0] == board[i][1] == board[i][2] == last_played):
                return True
            elif (board[0][i] == board[1][i] == board[2][i] == last_played):
                return True
        if (board[0][0] == board[1][1] == board[2][2] == last_played):
            return True
        if (board[0][2] == board[1][1] == board[2][0] == last_played):
            return True
        return Game.tie(board)
    
    def tie(board):
        empty_space = 0
        for row in board:
            for cell in row:
                if cell == " ":
                    empty_space += 1
        if empty_space == 0:
            return True
        return False
    
    @staticmethod
    def get_move_coop(turn):
        if (turn % 2 == 0):
            pos = input("Player 1, choose a position (1-9): ")
        else:
            pos = input("Player 2, choose a position (1-9): ")
        if (not pos.isdigit()):
            print("Invalid input, try again.")
            return Game.get_move_coop(turn)
        return int(pos)

    def print_board(self):
        board = self.get_board
        print("|".join(board[0]))
        print("".join(["-","-","-","-","-"]))
        print("|".join(board[1]))
        print("".join(["-","-","-","-","-"]))
        print("|".join(board[2]))