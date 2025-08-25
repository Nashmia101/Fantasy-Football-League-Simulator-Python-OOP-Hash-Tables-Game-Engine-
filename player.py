"""
Handles player-related operations and statistics for football season simulation.

The Player class tracks individual player information like name, position, age, and performance statistics.
It also manages player attributes, resets and update statistics, and possess the ability to retrieve individual player's data
Key features include managing player information, resetting and updating player performance stats, accessing and modifying player statistics
"""

from __future__ import annotations
__author__ = "Nashmia Shakeel"
from constants import PlayerPosition, PlayerStats
from data_structures.hash_table_separate_chaining import HashTableSeparateChaining

from data_structures.array_sorted_list import ArraySortedList
class Player:

    def __init__(self, name: str, position: PlayerPosition, age: int) -> None:
        """
        Constructor for the Player class

        Args:
            name (str): The name of the player
            position (PlayerPosition): The position of the player
            age (int): The age of the player

        Returns:
            None

        Complexity:
            Best Case Complexity: O(n)
            Worst Case Complexity: 0(n)

        Analysis:
            The loop runs n times, where n is the total number of player statistics in PlayerStats

        """
        self.name = name
        self.position = position
        if age < 18:
            raise ValueError ("Age is  invalid")
        else:
            self.age = age
        self.statistics = HashTableSeparateChaining(len(PlayerStats))
        self.reset_stats()


    def reset_stats(self) -> None:
        """
        Reset the stats of the player

        Returns:
            None

        Complexity:
            Best Case Complexity: O(n)
            Worst Case Complexity: O(n)

        Analysis:
            Here n is the total number of PlayerStats

        """
        for i in PlayerStats:
            self.statistics[i.value] = 0

    def get_name(self) -> str:
        """
        Get the name of the player

        Returns:
            str: The name of the player

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)

        Analysis:
            Because it performs a constant time operation of just returning the attribute
        """
        return self.name


    def get_position(self) -> PlayerPosition:
        """
        Get the position of the player

        Returns:
            PlayerPosition: The position of the player

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)

        Analysis:
            Because it performs a constant time operation of just returning the attribute
        """
        return self.position

    def get_statistics(self) -> HashTableSeparateChaining:
        """
        Get the statistics of the player

        Returns:
            statistics: The players' statistics

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)

        Analysis:
            Because it performs a constant time operation of just returning the attribute

        """
        return self.statistics



    def __setitem__(self, statistic: PlayerStats, value: int) -> None:
        """
        Set the value of the player's stat based on the key that is passed.

        Args:
            statistic (PlayerStat): The key of the stat
            value (int): The value of the stat

        Returns:
            None

        Complexity:
             Best Case Complexity: O(K+N)
             Worst Case Complexity: O(K+N)

        Analysis:
            Where N represents the number of elements in the chain resulting from collisions, and K refers to the length of the key (specifically, the length of the statistic's name), the position is determined based on the key's size during value assignment. The worst-case scenario arises when searching for a key within the linked list, which requires traversing the entire chain

        """
        if statistic in PlayerStats:
            self.statistics[statistic.value] = value

    def __getitem__(self, statistic: PlayerStats) -> int:
        """
        Get the value of the player's stat based on the key that is passed.

        Args:
            statistic (PlayerStat): The key of the stat

        Returns:
            int: The value of the stat

         Complexity:
             Best Case Complexity: O(K+N)
             Worst Case Complexity: O(K+N)

        Analysis:
            Where N represents the number of elements in the chain resulting from collisions, and K refers to the length of the key (specifically, the length of the statistic's name), the position is determined based on the key's size during value assignment. The worst-case scenario arises when searching for a key within the linked list, which requires traversing the entire chain

        """
        return self.statistics[statistic.value]

    def __str__(self) -> str:
        """
        Optional but highly recommended.

        You may choose to implement this method to help you debug.
        However your code must not rely on this method for its functionality.

        Returns:
            str: The string representation of the player object.

        Complexity:
            Analysis not required.
        """
        return f"Player(name={self.name}, position={self.position.value}, age={self.age})"

    def __repr__(self) -> str:
        """Returns a string representation of the Player object.
        Useful for debugging or when the Player is held in another data structure."""
        return str(self)


