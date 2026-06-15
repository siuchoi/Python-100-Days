"""
Poker card game classes consolidated from multiple examples.

Duplicated in:
- Day31-35/code/example14.py
- 公开课/.../part03/example.py
"""
import random
from enum import Enum, unique


@unique
class Suite(Enum):
    """Card suites (enumeration)."""
    SPADE, HEART, CLUB, DIAMOND = range(4)

    def __lt__(self, other):
        return self.value < other.value


class Card:
    """A single playing card."""

    SUITE_SYMBOLS = ('♠️', '♥️', '♣️', '♦️')
    FACE_NAMES = ('', 'A', '2', '3', '4', '5', '6',
                  '7', '8', '9', '10', 'J', 'Q', 'K')

    def __init__(self, suite, face):
        self.suite = suite
        self.face = face

    def __repr__(self):
        return self.__str__()

    def __str__(self):
        return f'{self.SUITE_SYMBOLS[self.suite.value]} {self.FACE_NAMES[self.face]}'


class Poker:
    """A standard 52-card deck."""

    def __init__(self):
        self.index = 0
        self.cards = [Card(suite, face)
                      for suite in Suite
                      for face in range(1, 14)]

    def shuffle(self):
        """Shuffle the deck and reset the deal index."""
        self.index = 0
        random.shuffle(self.cards)

    def deal(self):
        """Deal the next card from the deck."""
        card = self.cards[self.index]
        self.index += 1
        return card

    @property
    def has_more(self):
        """Check if there are more cards to deal."""
        return self.index < len(self.cards)


class Player:
    """A card game player."""

    def __init__(self, name):
        self.name = name
        self.cards = []

    def get_card(self, card):
        """Add a card to the player's hand."""
        self.cards.append(card)

    def arrange(self):
        """Sort cards by suite and face."""
        self.cards.sort(key=lambda card: (card.suite, card.face))
