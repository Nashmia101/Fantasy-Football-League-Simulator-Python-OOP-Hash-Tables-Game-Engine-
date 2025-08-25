"""
This module creates the Season class which is responsible for creating the football season schedule,
simulating matches, and tracking results on a weekly basis.It also manages the interaction between players and teams and
updating both players and team statistics after each match.
It also takes care of scheduling changes and rescheduling games when upon need,and updating the leaderboard based on match final statistics.
Key features include season simulation, leaderboard updates, and support for managing multiple weeks of matches, including rescheduling and delaying games.
"""

from __future__ import annotations
__author__ = "Nashmia Shakeel"
from game_simulator import GameSimulator
from data_structures.bset import BSet
from data_structures.referential_array import ArrayR
from dataclasses import dataclass
from team import Team
from typing import Generator, Union
from data_structures.array_sorted_list import ArraySortedList
from constants import GameResult, PlayerPosition, PlayerStats, TeamStats, ResultStats
from data_structures.linked_queue import LinkedQueue
from data_structures.linked_list import LinkedList
from algorithms.mergesort import mergesort

@dataclass
class Game:
    """
    Simple container for a game between two teams.
    Both teams must be team objects, there cannot be a game without two teams.

    Note: Python will automatically generate the init for you.
    Use Game(home_team: Team, away_team: Team) to use this class.
    See: https://docs.python.org/3/library/dataclasses.html
    """
    home_team: Team = None
    away_team: Team = None


class WeekOfGames:
    """
    Simple container for a week of games.

    A fixture must have at least one game.
    """

    def __init__(self, week: int, games: ArrayR[Game]) -> None:
        """
        Container for a week of games.

        Args:
            week (int): The week number.
            games (ArrayR[Game]): The games for this week.
        """
        self.games: ArrayR[Game] = games
        self.week: int = week

    def get_games(self) -> ArrayR:
        """
        Returns the games in a given week.

        Returns:
            ArrayR: The games in a given week.

        Complexity:
        Best Case Complexity: O(1)
        Worst Case Complexity: O(1)
        """
        return self.games

    def get_week(self) -> int:
        """
        Returns the week number.

        Returns:
            int: The week number.

        Complexity:
        Best Case Complexity: O(1)
        Worst Case Complexity: O(1)
        """
        return self.week

    def __iter__(self) -> WeekOfGames:
        """
        Returns the iterator object itself.
        Complexity:
        Best Case Complexity: O(1)
        Worst Case Complexity: O(1)
        Analysis:
        Setting the index to 0 and returning the iterator object itself are both constant-time operations.
        """
        self.index = 0
        return self

    def __next__(self) -> Game:
        """
        Returns the next game in the games array.
        Complexity:
        Best Case Complexity: O(1)
        Worst Case Complexity: O(1)
        Analysis:
        Accessesing the next element in the games array using an index is a constant-time operation and
        incrementing the index is also a constant time operation and if the index is out of bounds it raises a StopIteration which is also a constant time operation.
        """
        try:
            next_game = self.games[self.index]
        except IndexError:
            raise StopIteration
        self.index = self.index + 1
        return next_game


class Season:

    def __init__(self, teams: ArrayR[Team]) -> None:
        """
        Initializes the season with a schedule.

        Args:
            teams (ArrayR[Team]): The teams played in this season.

        Complexity:
        Best Case Complexity: O(n + nlogn + n^2)
        Worst Case Complexity: O(n + nlogn + n^2),
                              where n is the number of teams in the season.

        Analysis:
        Here n is the number of teams in the season.
        Initializing self.leaderboard using ArrayR has complexity of O(n)).
        Copying the teams into the leaderboard involves iterating through the teams which would ultimately have the complexity of O(n).
        Sorting the leaderboard through mergesort has a complexity of O(nlog)
        Generating a schedule through generate_schedule() is O(N^2).
        and finally converting the schedule into linked lists by appending each item has the complexity of O(n).
        Hence, the overall time complexity is O(n + nlogn + n^2), where the n^2 term dominates the complexity.
        """
        self.teams = teams
        self.leaderboard = ArrayR(len(teams))


        start = 0
        for t in self.teams:
            self.leaderboard[start] = t
            start = start + 1
        mergesort(self.leaderboard, key=lambda team: team.get_name())

        self.schedule = LinkedList()

        generate_schedule = self._generate_schedule()
        for w in range(len(generate_schedule)):
            self.schedule.append(generate_schedule[w])

    def _generate_schedule(self) -> ArrayR[ArrayR[Game]]:
        """
        Generates a schedule by generating all possible games between the teams.

        Return:
            ArrayR[ArrayR[Game]]: The schedule of the season.
                The outer array is the weeks in the season.
                The inner array is the games for that given week.

        Complexity:
            Best Case Complexity: O(N^2) where N is the number of teams in the season.
            Worst Case Complexity: O(N^2) where N is the number of teams in the season.
        """
        num_teams: int = len(self.teams)
        weekly_games: list[ArrayR[Game]] = []
        flipped_weeks: list[ArrayR[Game]] = []
        games: list[Game] = []

        # Generate all possible matchups (team1 vs team2, team2 vs team1, etc.)
        for i in range(num_teams):
            for j in range(i + 1, num_teams):
                games.append(Game(self.teams[i], self.teams[j]))

        # Allocate games into each week ensuring no team plays more than once in a week
        week: int = 0
        while games:
            current_week: list[Game] = []
            flipped_week: list[Game] = []
            used_teams: BSet = BSet()

            week_game_no: int = 0
            for game in games[:]:  # Iterate over a copy of the list
                if game.home_team.get_number() not in used_teams and game.away_team.get_number() not in used_teams:
                    current_week.append(game)
                    used_teams.add(game.home_team.get_number())
                    used_teams.add(game.away_team.get_number())

                    flipped_week.append(Game(game.away_team, game.home_team))
                    games.remove(game)
                    week_game_no += 1

            weekly_games.append(ArrayR.from_list(current_week))
            flipped_weeks.append(ArrayR.from_list(flipped_week))
            week += 1

        return ArrayR.from_list(weekly_games + flipped_weeks)

    def simulate_season(self) -> None:
        """
        Simulates the season.

        Complexity:
            Assume simulate_game is O(1)
            Remember to define your variables and their complexity.

        Complexity:
        Best Case Complexity: O(((p^2) * m * (n^2)) + N log N)
        Worst Case Complexity: O(((p^2) * m * (n^2)) + N log N)

        Analysis:
        p is the total number of games in the season.
        N is the total number of teams.
        n is the number of players per team.
        m is the number of statistics in ResultStats.


        The method iterates over all the games in the season using for loop simulating one game at a time. As each game involves multiple operations iterating over all the games leads to a complexity of O(p^2)
        For each statistic in ResultStats the method iterates over both the home and away teams through two seperate foor loops. It iterates over the players on each team (with n players per team) to update statistics like goals, assists, and tackles and interceptions.
        This results in O(n^2) complexity for each team and O(mn^2) overall where m is the number of statistics being updated
        Sorting of the teams according to their statistics are done by calling sort_teams method which uses mergesort to sort the teams hence it has complexity of NlogN
        Updating Wins, loses and draws for each team includes constant time operations hence its complexity is O(1) which is dominated by other complexities in the method
        Hence the overall complexity is dominated by O(((p^2) * m * (n^2)) + N log N)
        """
        next_game_season = self.get_next_game()
        for j in next_game_season:
            outcome = GameSimulator.simulate(j.home_team,j.away_team)
            j.home_team[TeamStats.GOALS_FOR] += outcome[ResultStats.HOME_GOALS.value]
            j.home_team[TeamStats.GOALS_AGAINST] += outcome[ResultStats.AWAY_GOALS.value]

            j.away_team[TeamStats.GOALS_FOR] += outcome[ResultStats.AWAY_GOALS.value]
            j.away_team[TeamStats.GOALS_AGAINST] += outcome[ResultStats.HOME_GOALS.value]

            if outcome[ResultStats.GOAL_SCORERS.value] is not None:
                for score_name in outcome[ResultStats.GOAL_SCORERS.value]:
                    for s in j.home_team.get_players():
                        if s.get_name() == score_name:
                            s.statistics[PlayerStats.GOALS.value] += 1
                            break
                    for s in j.away_team.get_players():
                        if s.get_name() == score_name:
                            s.statistics[PlayerStats.GOALS.value] += 1
                            break

            if outcome[ResultStats.GOAL_ASSISTS.value] is not None:
                for assist_name in outcome[ResultStats.GOAL_ASSISTS.value]:
                    for a in j.home_team.get_players():
                        if a.get_name() == assist_name:
                            a.statistics[PlayerStats.ASSISTS.value] += 1
                            break
                    for a in j.away_team.get_players():
                        if a.get_name() == assist_name:
                            a.statistics[PlayerStats.ASSISTS.value] += 1
                            break

            if outcome[ResultStats.TACKLES.value] is not None:
                for tackle_name in outcome[ResultStats.TACKLES.value]:
                    for t in j.home_team.get_players():
                        if t.get_name() == tackle_name:
                            t.statistics[PlayerStats.TACKLES.value] += 1
                            break
                    for t in j.away_team.get_players():
                        if t.get_name() == tackle_name:
                            t.statistics[PlayerStats.TACKLES.value] += 1
                            break

            if outcome[ResultStats.INTERCEPTIONS.value] is not None:
                for inter_name in outcome[ResultStats.INTERCEPTIONS.value]:
                    for r in j.home_team.get_players():
                        if r.get_name() == inter_name:
                            r.statistics[PlayerStats.INTERCEPTIONS.value] += 1
                            break
                    for r in j.away_team.get_players():
                        if r.get_name() == inter_name:
                            r.statistics[PlayerStats.INTERCEPTIONS.value] += 1
                            break

            if outcome[ResultStats.HOME_GOALS.value] > outcome[ResultStats.AWAY_GOALS.value]:
                j.home_team[TeamStats.WINS] += 1
                j.away_team[TeamStats.LOSSES] += 1

            elif outcome[ResultStats.HOME_GOALS.value] == outcome[ResultStats.AWAY_GOALS.value]:
                j.home_team[TeamStats.DRAWS] += 1
                j.away_team[TeamStats.DRAWS] += 1

            else:
                j.home_team[TeamStats.LOSSES] += 1
                j.away_team[TeamStats.WINS] += 1

        self.sort_teams(self.leaderboard)



    def delay_week_of_games(self, orig_week: int, new_week: Union[int, None] = None) -> None:
        """
        Delay a week of games from one week to another.

        Args:
            orig_week (int): The original week to move the games from.
            new_week (Union[int, None]): The new week to move the games to. If this is None, it moves the games to the end of the season.

        Complexity:
            Best Case Complexity: O(n)
            Worst Case Complexity: O(n)

        Analysis:
            here n is the length of the list of week of games
            Inserting and deleting the delayed week at a new position may require iterating through the entire list to find the correct index
        """
        check = orig_week-1
        week_to_delay = self.schedule.delete_at_index(check)
        if new_week is None:
            self.schedule.append(week_to_delay)
        else:
            count = (new_week - 1)
            self.schedule.insert(count,week_to_delay)
        return None

    def get_next_game(self) -> Union[Generator[Game], None]:
        """
        Gets the next game in the season.

        Returns:
            Game: The next game in the season.
            or None if there are no more games left.

        Complexity:
            Best Case Complexity: O(n^2)
            Worst Case Complexity: O(n^2)

        Analysis:
            Here n is the number of teams in the season yielding each game in the schedule by iterating through both the schedule and the games resulting in nested loops

        """
        while (len(self.schedule)) != 0:
            game = self.schedule.delete_at_index(0)
            for i in game:
                yield i
        return None

    def get_leaderboard(self) -> ArrayR[ArrayR[Union[int, str]]]:
        """
        Generates the final season leaderboard.

        Returns:
            ArrayR(ArrayR[ArrayR[Union[int, str]]]):
                Outer array represents each team in the leaderboard
                Inner array consists of 10 elements:
                    - Team name (str)
                    - Games Played (int)
                    - Points (int)
                    - Wins (int)
                    - Draws (int)
                    - Losses (int)
                    - Goals For (int)
                    - Goals Against (int)
                    - Goal Difference (int)
                    - Previous Five Results (ArrayR(str)) where result should be WIN LOSS OR DRAW

        Complexity:
            Best Case Complexity: O(n)
            Worst Case Complexity: O(n)

        Analysis:
            Here n is the number of teams in the season
            The method iterates through each team (O(n)) and processes a fixed number of statistics for each team which is a constant time operation.
            Retrieving and processing the last five results is also a constant time operation
            Therefore, the overall time complexity is O(n)

        """
        list_team = list(TeamStats)
        end_leaderboard = ArrayR(len(self.leaderboard))
        for i in range(len(self.leaderboard)):
            current_team = self.leaderboard[i]
            current_statistics = ArrayR(10)
            current_statistics[0] = current_team.get_name()
            k = 1
            c = 0
            while k < 9:
                current_statistics[k] = current_team.statistics[list_team[c].value]
                k = k + 1
                c = c + 1
            end_five = current_team.get_last_five_results()
            if end_five is not None:
                last_five = []
                for e in end_five:
                    last_five.append(e.name)
                    end_array = ArrayR.from_list(end_five)
                    current_statistics[k] = end_array
            else:
                current_statistics[k] = ArrayR(0)

            end_leaderboard[i] = current_statistics


        return end_leaderboard


    def get_teams(self) -> ArrayR[Team]:
        """
        Returns:
            PlayerPosition (ArrayR(Team)): The teams participating in the season.

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)

        Analysis:
            It is a constant time operation as it simply returns a reference to the array
        """
        return self.teams


    def __len__(self) -> int:
        """
        Returns the number of teams in the season.

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)

        Analysis:
            Accessing the length attribute of an array is a constant time operation.
        """
        num = len(self.teams)
        return num

    def __str__(self) -> str:
        """
        Optional but highly recommended.

        You may choose to implement this method to help you debug.
        However your code must not rely on this method for its functionality.

        Returns:
            str: The string representation of the season object.

        Complexity:
            Analysis not required.
        """
        raise NotImplementedError


    def __repr__(self) -> str:
        """Returns a string representation of the Season object.
        Useful for debugging or when the Season is held in another data structure."""
        return str(self)

    def sort_teams(self,teams: ArrayR[Team]) -> None:

        """
            Sorts the Teams according to Points, Goal difference, Goals for or names

            Args:
            teams (ArrayR[Team]): The teams played in this season.

            Complexity:
            Best Case Complexity: O(n log n)
            Worst Case Complexity: O(n log n)

            Analysis:
            where n is the number of teams
            The teams get sorted by mergesort according on Points, Goal difference, Goals for, or Team name,
            and that has the complexity of O(n log n).
            After sorting the teams the leaderboard is updated by iterating over the sorted teams,
            which has a complexity of O(n).
            Hence the overall complexity is dominated by O(n log n), resulting in O(n log n) as the complexity.

        """

        self.teams = mergesort(self.teams, key=lambda team: (
            -team.statistics[TeamStats.POINTS.value],
            -team.statistics[TeamStats.GOALS_DIFFERENCE.value],
            -team.statistics[TeamStats.GOALS_FOR.value],
            team.name
        ))

        for i in range(len(self.teams)):
            self.leaderboard[i] = self.teams[i]




