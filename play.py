from game import Game


num_players = input("Enter number of players (1 or 2): ")
while (not num_players == "1" and not num_players == "2"):
    print("Invalid number of players, try again.")
    num_players = input("Enter number of players (1 or 2): ")
game = Game(int(num_players))
game.run_game()