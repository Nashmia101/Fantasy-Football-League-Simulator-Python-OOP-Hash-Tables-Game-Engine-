"""
The Team class tracks key performance statistics which include goals scored, goals against, and wins, draws, losses.
It also manages player statistics individual, updates match results, and evaluates team success. The class also supports
comparing teams, managing standings, and simulating match outcomes.Key features are Tracking team and player statistics,resetting and updating team statistics
and comparing teams based on performance statistics and getting returning the last five match results
"""

from __future__ import annotations
__author__ = "Nashmia Shakeel"
from data_structures.referential_array import ArrayR
from constants import GameResult, PlayerPosition, PlayerStats, TeamStats
from player import Player
from typing import Collection, Union, TypeVar
from data_structures.hash_table_separate_chaining import HashTableSeparateChaining
from data_structures.linked_list import LinkedList
T = TypeVar("T")


class Team:
    count = 0
    def __init__(self, team_name: str, players: ArrayR[Player]) -> None:
        """
        Constructor for the Team class

        Args:
            team_name (str): The name of the team
            players (ArrayR[Player]): The players of the team

        Returns:
            None

        Complexity:
            Best Case Complexity: O(n)
            Worst Case Complexity: O(n)
                Here O(n) = O(k + p + m)
                where k = size of TeamStats.
                      p = size of PlayerPosition.
                      m = number of players.
        """
        Team.count = Team.count + 1
        self.number = 0 + Team.count
        self.name = team_name
        self.statistics = HashTableSeparateChaining(len(TeamStats))
        self.position_player = HashTableSeparateChaining(len(PlayerPosition))
        for p in PlayerPosition:
            self.position_player[p.value] = LinkedList()
        for r in players:
            self.position_player[r.position.value].append(r)
        self.reset_stats()

    def reset_stats(self) -> None:
        """
        Resets all the statistics of the team to the values they were during init.

        Complexity:
            Best Case Complexity: O(n)
            Worst Case Complexity: O(n)

        Analysis:
            Here n is the total number of PlayerStats
        """
        for i in TeamStats:
            if i == TeamStats.LAST_FIVE_RESULTS:
                self.statistics[i.value] = LinkedList()
            else:
                self.statistics[i.value] = 0



    def add_player(self, player: Player) -> None:
        """
        Adds a player to the team.

        Args:
            player (Player): The player to add

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)

        Analysis:
            Because appending to the end of the list is constant time operation.
        """
        self.position_player[player.position.value].append(player)


    def remove_player(self, player: Player) -> None:
        """
        Removes a player from the team.

        Args:
            player (Player): The player to remove

        Returns:
            None

        Best Case Complexity: O(n)
        Worst Case Complexity: O(n)

        Analysis:

            Where n is the number of players in the list this occurs when searching for a specific index, requiring a linear search through the entire linked data structure. Once the index is found, the element is then deleted at that position.
        """
        current_position = self.position_player[player.position.value]
        if player in current_position:
            index = current_position.index(player)
            current_position.delete_at_index(index)

    def get_number(self) -> int:
        """
        Returns the number of the team.

        Complexity:
            Analysis not required.
        """
        return self.number

    def get_name(self) -> str:
        """
        Returns the name of the team.

        Complexity:
            Analysis not required.
        """
        return self.name

    def get_players(self, position: Union[PlayerPosition, None] = None) -> Union[Collection[Player], None]:
        """
        Returns the players of the team that play in the specified position.
        If position is None, it should return ALL players in the team.
        You may assume the position will always be valid.
        Args:
            position (Union[PlayerPosition, None]): The position of the players to return

        Returns:
            Collection[Player]: The players that play in the specified position
            held in a valid data structure provided to you within
            the data_structures folder this includes the ArrayR
            which was previously prohibited.

            None: When no players match the criteria / team has no players

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(n^2)

        Analysis:

            Best case: This is a constant time operation as if the position is not none players at that position are directly returned
            Worst case: This occurs when the position is None requiring an iteration through all positions and players in order to create a linked list.
                here n*n = k * m -> n^2
                here k is the number of player positions
                here m is the number of players at each position.

        """
        if position is not None:
            if position.value in self.position_player:
                if len(self.position_player[position.value]) != 0:
                    return self.position_player[position.value]
            else:
                return None

        else:
            total_players = LinkedList()

            for i in self.position_player.values():
                for p in i:
                    total_players.append(p)
            if len(total_players) != 0:
                return total_players
            else:
                return None

    def get_statistics(self) -> HashTableSeparateChaining:
        """
        Get the statistics of the team

        Returns:
            statistics: The teams' statistics

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)

        Analysis:
            Because it performs a constant time operation of just returning the attribute
        """
        return self.statistics

    def get_last_five_results(self) -> Union[Collection[GameResult], None]:
        """
        Returns the last five results of the team.
        If the team has played less than five games,
        return all the result of all the games played so far.

        For example:
        If a team has only played 4 games and they have:
        Won the first, lost the second and third, and drawn the last,
        the array should be an array of size 4
        [GameResult.WIN, GameResult.LOSS, GameResult.LOSS, GameResult.DRAW]

        **Important Note:**
        If this method is called before the team has played any games,
        return None the reason for this is explained in the specefication.

        Returns:
            Collection[GameResult]: The last five results of the team
            or
            None if the team has not played any games.

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)

        Analysis:
            If the results list is None or empty,
            or if there are fewer than or equal to 5 results, and returns
            the results directly which is a constant time operation.
            If the team has played 5 games or more than 5 games then it
            slices the last 5 results from the list. Slicing a fixed number
            of elements from a list is a constant time operation.
        """
        last_results = self.statistics[TeamStats.LAST_FIVE_RESULTS.value]
        if last_results is None or len(last_results) == 0:
            return None
        elif len(last_results) <= 5:
            return last_results
        return last_results[-5:]


    def get_top_x_players(self, player_stat: PlayerStats, num_players: int) -> list[tuple[int, str, Player]]:
        """
        Note: This method is only required for FIT1054 students only!

        Args:
            player_stat (PlayerStats): The player statistic to use to order the top players
            num_players (int): The number of players to return from this team

        Return:
            list[tuple[int, str, Player]]: The top x players from this team
        Complexity:
            Best Case Complexity:
            Worst Case Complexity:
        """
        raise NotImplementedError

    def __setitem__(self, statistic: TeamStats, value: int) -> None:
        """
        Updates the team's statistics.

        Args:
            statistic (TeamStats): The statistic to update
            value (int): The new value of the statistic

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(n^2)

        Analysis:

        Best case: Because if the statistic being passed is GOALS_FOR or GOALS_AGAINST then updating either one of them is a constant-time operation.
        Worst case: If the statistic being passed is not GOALS_FOR or GOALS_AGAINST then we would have to iterate over two loops in order to update WINS ,DRAWS , LOSSES which would result in a dominate compexity of O(n^2) where n is number of players at each position in the team
        """
        if statistic == TeamStats.WINS:
            actual_value = value - self.statistics[TeamStats.WINS.value]
            self.statistics[TeamStats.WINS.value] = self.statistics[TeamStats.WINS.value] + actual_value
            self.statistics[TeamStats.GAMES_PLAYED.value] = self.statistics[TeamStats.GAMES_PLAYED.value] + actual_value
            self.statistics[TeamStats.POINTS.value] = self.statistics[TeamStats.POINTS.value] + (actual_value * GameResult.WIN.value)
            last_results = self.statistics[TeamStats.LAST_FIVE_RESULTS.value]
            if len(last_results) == 5:
                last_results.delete_at_index(0)
                last_results.append(GameResult.WIN)
            else:
                last_results.append(GameResult.WIN)

            for p in self.position_player.values():
                for i in p:
                    i.statistics[PlayerStats.GAMES_PLAYED.value] = i.statistics[PlayerStats.GAMES_PLAYED.value] + actual_value

        elif statistic == TeamStats.DRAWS:
            actual_value = value - self.statistics[TeamStats.DRAWS.value]
            self.statistics[TeamStats.DRAWS.value] = self.statistics[TeamStats.DRAWS.value] + actual_value
            self.statistics[TeamStats.GAMES_PLAYED.value] = self.statistics[TeamStats.GAMES_PLAYED.value] + actual_value
            self.statistics[TeamStats.POINTS.value] = self.statistics[TeamStats.POINTS.value] +  (actual_value * GameResult.DRAW.value)
            last_results = self.statistics[TeamStats.LAST_FIVE_RESULTS.value]
            if len(last_results) == 5:
                last_results.delete_at_index(0)
                last_results.append(GameResult.DRAW)
            else:
                last_results.append(GameResult.DRAW)

            for p in self.position_player.values():
                for i in p:
                    i.statistics[PlayerStats.GAMES_PLAYED.value] = i.statistics[PlayerStats.GAMES_PLAYED.value] + actual_value

        elif statistic == TeamStats.LOSSES:
            actual_value = value - self.statistics[TeamStats.LOSSES.value]
            self.statistics[TeamStats.LOSSES.value] = self.statistics[TeamStats.LOSSES.value] + actual_value
            self.statistics[TeamStats.GAMES_PLAYED.value] = self.statistics[TeamStats.GAMES_PLAYED.value] + actual_value
            self.statistics[TeamStats.POINTS.value] = self.statistics[TeamStats.POINTS.value] + (actual_value * GameResult.LOSS.value)
            last_results = self.statistics[TeamStats.LAST_FIVE_RESULTS.value]
            if len(last_results) == 5:
                last_results.delete_at_index(0)
                last_results.append(GameResult.LOSS)
            else:
                last_results.append(GameResult.LOSS)

            for p in self.position_player.values():
                for i in p:
                    i.statistics[PlayerStats.GAMES_PLAYED.value] = i.statistics[PlayerStats.GAMES_PLAYED.value] + actual_value

        elif statistic == TeamStats.GOALS_FOR:
            self.statistics[TeamStats.GOALS_FOR.value] = value
            diff = (self.statistics[TeamStats.GOALS_FOR.value] - self.statistics[TeamStats.GOALS_AGAINST.value])
            self.statistics[TeamStats.GOALS_DIFFERENCE.value] = diff

        elif statistic == TeamStats.GOALS_AGAINST:
            self.statistics[TeamStats.GOALS_AGAINST.value] = value
            diff = (self.statistics[TeamStats.GOALS_FOR.value] - self.statistics[TeamStats.GOALS_AGAINST.value])
            self.statistics[TeamStats.GOALS_DIFFERENCE.value] = diff

    def __getitem__(self, statistic: TeamStats) -> int:
        """
        Returns the value of the specified statistic.

        Args:
            statistic (TeamStats): The statistic to return

        Returns:
            int: The value of the specified statistic

        Raises:
            ValueError: If the statistic is invalid

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)

        Analysis:
            The check to see if the statistic exists in self.statistics is done using the in operator which operates in constant time O(1) for dictionaries
        """
        if statistic.value in self.statistics:
            return self.statistics[statistic.value]
        else:
            raise ValueError ("the statistic is invalid")

    def __len__(self) -> int:
        """
        Returns the number of players in the team.

        Complexity:
            Best Case Complexity: O(n)
            Worst Case Complexity: O(n)

        Analysis:
            Iterations over all player Linkedlist are performed
            and then the number of players in each position are summed. Since it iterates over
            player once, the time complexity is O(n) where n is the number of total players
        """
        total_length = 0

        for s in self.position_player.values():
            total_length = total_length + len(s)

        return total_length

    def __str__(self) -> str:
        """
        Optional but highly recommended.

        You may choose to implement this method to h
        elp you debug.
        However your code must not rely on this method for its functionality.

        Returns:
            str: The string representation of the team object.

        Complexity:
            Analysis not required.
        """
        return f"Team {self.name} (number = {self.number}) with {len(self)} players."

    def __repr__(self) -> str:
        """Returns a string representation of the Team object.
        Useful for debugging or when the Team is held in another data structure."""
        return str(self)

    def __lt__(self, other: Team) -> bool:
        """
        Compares two teams based on points, goal difference, goals for, and team name.

        Args:
            other (Team): The other team to compare against.

        Returns:
            bool: True if this team should come before the other team, False otherwise.

        Complexity:
        Best Case Complexity: O(1)
        Worst Case Complexity: O(1)

        Analysis:
        The method performs a constant number of comparisons between integer values
        of points, goal difference, goals for and team names. Each comparison
        and dictionary lookup is a constant-time operation
        """

        if self.statistics[TeamStats.POINTS.value] != other.statistics[TeamStats.POINTS.value]:
            if self.statistics[TeamStats.POINTS.value] < other.statistics[TeamStats.POINTS.value]:
                return True
        elif self.statistics[TeamStats.GOALS_DIFFERENCE.value] != other.statistics[TeamStats.GOALS_DIFFERENCE.value]:
            if self.statistics[TeamStats.GOALS_DIFFERENCE.value] < other.statistics[TeamStats.GOALS_DIFFERENCE.value]:
                return True
        elif self.statistics[TeamStats.GOALS_FOR.value] != other.statistics[TeamStats.GOALS_FOR.value]:
            if self.statistics[TeamStats.GOALS_FOR.value] < other.statistics[TeamStats.GOALS_FOR.value]:
                return True
        else:
            if self.name > other.name:
                return True

    def __eq__(self, other: Team) -> bool:
        """
        Checks if two teams are equal based on points, goal difference, goals for, and team name.

        Args:
            other (Team): The other team to compare against.

        Returns:
            bool: True if the teams are equal, False otherwise.

        Complexity:
        Best Case Complexity: O(1)
        Worst Case Complexity: O(1)

        Analysis:
        The method performs a constant number of comparisons between integer values
        of points, goal difference, goals for and team names. Each comparison
        and dictionary lookup is a constant-time operation
        """
        if self.statistics[TeamStats.POINTS.value] != other.statistics[TeamStats.POINTS.value]:
            return False
        if self.statistics[TeamStats.GOALS_DIFFERENCE.value] != other.statistics[TeamStats.GOALS_DIFFERENCE.value]:
            return False
        if self.statistics[TeamStats.GOALS_FOR.value] != other.statistics[TeamStats.GOALS_FOR.value]:
            return False
        if self.name != other.name:
            return False
        return True


