import argparse
import random
import time

random.seed(0)


class Die:
    def roll(self):
        return random.randint(1, 6)


class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0

    def decide(self, turn_total):
        choice = input(f"{self.name}, enter 'r' to roll or 'h' to hold: ").strip().lower()
        while choice not in ["r", "h"]:
            choice = input("Invalid choice. Enter 'r' to roll or 'h' to hold: ").strip().lower()
        return choice

    def add_points(self, points):
        self.score += points


class HumanPlayer(Player):
    pass


class ComputerPlayer(Player):
    def decide(self, turn_total):
        hold_value = min(25, 100 - self.score)
        if turn_total >= hold_value:
            print(f"{self.name} chooses to hold")
            return "h"
        else:
            print(f"{self.name} chooses to roll")
            return "r"


class PlayerFactory:
    @staticmethod
    def create_player(player_type, name):
        if player_type == "human":
            return HumanPlayer(name)
        elif player_type == "computer":
            return ComputerPlayer(name)
        else:
            raise ValueError("Player type must be 'human' or 'computer'")


class Game:
    def __init__(self, player1_type, player2_type):
        self.players = [
            PlayerFactory.create_player(player1_type, "Player 1"),
            PlayerFactory.create_player(player2_type, "Player 2")
        ]
        self.die = Die()
        self.current_player_index = 0

    def switch_turn(self):
        self.current_player_index = 1 - self.current_player_index

    def get_current_player(self):
        return self.players[self.current_player_index]

    def get_winner(self):
        if self.players[0].score > self.players[1].score:
            return self.players[0]
        elif self.players[1].score > self.players[0].score:
            return self.players[1]
        else:
            return None

    def play_turn(self, player):
        turn_total = 0

        while True:
            print(f"\n{player.name}'s turn")
            print(f"Total score: {player.score}")
            print(f"Current turn total: {turn_total}")

            choice = player.decide(turn_total)

            if choice == "r":
                roll = self.die.roll()
                print(f"{player.name} rolled a {roll}")

                if roll == 1:
                    print(f"{player.name} rolled a 1 and loses all points for this turn.")
                    return
                else:
                    turn_total += roll
                    print(f"Turn total is now {turn_total}")
            else:
                player.add_points(turn_total)
                print(f"{player.name} holds.")
                print(f"{player.name}'s total score is now {player.score}")
                return

    def play_game(self):
        print("Welcome to Pig!")
        print("First player to reach 100 points wins.")

        while True:
            player = self.get_current_player()
            self.play_turn(player)

            if player.score >= 100:
                print(f"\n{player.name} wins with {player.score} points!")
                break

            self.switch_turn()


class TimedGameProxy:
    def __init__(self, game):
        self.game = game
        self.start_time = time.time()
        self.time_limit = 60

    def time_up(self):
        return (time.time() - self.start_time) >= self.time_limit

    def play_game(self):
        print("Welcome to Timed Pig!")
        print("The game ends when a player reaches 100 or when one minute is up.")

        while True:
            if self.time_up():
                print("\nTime is up!")
                winner = self.game.get_winner()
                if winner is None:
                    print("The game is a tie!")
                else:
                    print(f"{winner.name} wins with {winner.score} points!")
                break

            player = self.game.get_current_player()
            self.game.play_turn(player)

            if player.score >= 100:
                print(f"\n{player.name} wins with {player.score} points!")
                break

            self.game.switch_turn()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--player1", required=True, choices=["human", "computer"])
    parser.add_argument("--player2", required=True, choices=["human", "computer"])
    parser.add_argument("--timed", action="store_true")
    args = parser.parse_args()

    game = Game(args.player1, args.player2)

    if args.timed:
        timed_game = TimedGameProxy(game)
        timed_game.play_game()
    else:
        game.play_game()


if __name__ == "__main__":
    main()