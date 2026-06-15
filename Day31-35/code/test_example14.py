from unittest import TestCase

from example14 import Suite, Card, Poker, Player


class TestSuite(TestCase):

    def test_suite_values(self):
        self.assertEqual(0, Suite.SPADE.value)
        self.assertEqual(1, Suite.HEART.value)
        self.assertEqual(2, Suite.CLUB.value)
        self.assertEqual(3, Suite.DIAMOND.value)

    def test_suite_comparison(self):
        self.assertTrue(Suite.SPADE < Suite.HEART)
        self.assertTrue(Suite.HEART < Suite.CLUB)
        self.assertTrue(Suite.CLUB < Suite.DIAMOND)


class TestCard(TestCase):

    def test_card_str(self):
        card = Card(Suite.SPADE, 1)
        self.assertIn('A', str(card))

    def test_card_repr(self):
        card = Card(Suite.HEART, 13)
        self.assertIn('K', repr(card))


class TestPoker(TestCase):

    def test_poker_init(self):
        poker = Poker()
        self.assertEqual(52, len(poker.cards))
        self.assertTrue(poker.has_more)

    def test_poker_deal(self):
        poker = Poker()
        card = poker.deal()
        self.assertIsInstance(card, Card)
        self.assertEqual(1, poker.index)

    def test_poker_deal_all(self):
        poker = Poker()
        count = 0
        while poker.has_more:
            poker.deal()
            count += 1
        self.assertEqual(52, count)
        self.assertFalse(poker.has_more)

    def test_poker_shuffle_resets_index(self):
        poker = Poker()
        poker.deal()
        poker.deal()
        self.assertEqual(2, poker.index)
        poker.shuffle()
        self.assertEqual(0, poker.index)


class TestPlayer(TestCase):

    def test_player_name(self):
        p = Player('东邪')
        self.assertEqual('东邪', p.name)

    def test_player_get_card(self):
        p = Player('西毒')
        p.get_card(Card(Suite.SPADE, 1))
        p.get_card(Card(Suite.HEART, 13))
        self.assertEqual(2, len(p.cards))

    def test_player_arrange(self):
        p = Player('南帝')
        p.get_card(Card(Suite.DIAMOND, 5))
        p.get_card(Card(Suite.SPADE, 3))
        p.get_card(Card(Suite.SPADE, 1))
        p.arrange()
        self.assertEqual(Suite.SPADE, p.cards[0].suite)
        self.assertEqual(1, p.cards[0].face)
        self.assertEqual(Suite.SPADE, p.cards[1].suite)
        self.assertEqual(3, p.cards[1].face)
        self.assertEqual(Suite.DIAMOND, p.cards[2].suite)
