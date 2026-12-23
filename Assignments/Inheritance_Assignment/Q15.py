# 15. Sports Management
# Player
# CricketPlayer
# Captain(CricketPlayer)

# Add captain-specific functionality.

# 15. Sports Management
# Player
# CricketPlayer(Player)
# Captain(CricketPlayer)

class Player:
    def __init__(self, name, sports):
        self.__name = name
        self.__sports = sports

    def display_player(self):
        print(f"Player Name: {self.__name}")
        print(f"Sports: {self.__sports}")


class CricketPlayer(Player):
    def __init__(self, name, sports, roll, team):
        super().__init__(name, sports)
        self.roll = roll
        self.team = team

    def display_cricketplayer(self):
        self.display_player()
        print(f"Roll: {self.roll}")
        print(f"Team: {self.team}")


class Captain(CricketPlayer):
    def __init__(self, name, sports, roll, team, captain_role):
        super().__init__(name, sports, roll, team)
        self.captain_role = captain_role

    def captain_detail(self):
        print("\nCaptain Details Are:")
        self.display_cricketplayer()
        print(f"Captain Role: {self.captain_role}")



obj = Captain("KP", "Cricket", "Batsman", "India", "Team Leader")

obj.captain_detail()