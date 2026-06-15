"""
Lottery number generation utility.

Duplicated in:
- 番外篇code/test03.py
- 公开课/.../part01/example04.py
"""
from random import randint, sample


def generate_lottery():
    """Generate a set of lottery numbers (6 red balls + 1 blue ball).

    Returns:
        list: 6 sorted red balls (1-33) followed by 1 blue ball (1-16).
    """
    red_balls = list(range(1, 34))
    selected_balls = sample(red_balls, 6)
    selected_balls.sort()
    selected_balls.append(randint(1, 16))
    return selected_balls


def display_lottery(balls):
    """Display lottery numbers with formatting.

    Prints red balls separated by spaces with a '|' before the blue ball.
    """
    for index, ball in enumerate(balls):
        print(f'{ball:0>2d}', end=' ')
        if index == len(balls) - 2:
            print('|', end=' ')
    print()
