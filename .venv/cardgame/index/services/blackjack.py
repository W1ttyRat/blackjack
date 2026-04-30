from random import shuffle
class BlackjackService:

    def __init__(self):
        self.deck = None

    def create_shuffled_deck(self):
        cards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        deck = [card + ' of ' + suit for card in cards for suit in suits]
        shuffle(deck)
        self.deck = deck
        return self.deck

    def deal_initial_hands(self):
        player_hand = [self.deck.pop(), self.deck.pop()]
        dealer_hand = [self.deck.pop(), self.deck.pop()]
        return player_hand, dealer_hand

    def hand_total_with_ace_rules(self, hand):
        # Calculate total treating Aces as 11 first, then adjust if bust
        total = 0
        aces = 0
        for card in hand:
            rank = card.split(' ')[0]
            if rank in ['J', 'Q', 'K']:
                total += 10
            elif rank == 'A':
                total += 11
                aces += 1
            else:
                total += int(rank)
        while total > 21 and aces:
            total -= 10
            aces -= 1
        return total

    def player_hit(self, hand):
        hand.append(self.deck.pop())
        return hand

    def player_stand(self, hand):
        return hand

    def dealer_play(self, hand):
        while self.hand_total_with_ace_rules(hand) < 17:
            hand.append(self.deck.pop())
        return hand

    def settle_game(self, player_hand, dealer_hand):
        player_total = self.hand_total_with_ace_rules(player_hand)
        dealer_total = self.hand_total_with_ace_rules(dealer_hand)

        if player_total > 21:
            return "Dealer wins!"
        elif dealer_total > 21:
            return "Player wins!"
        elif player_total > dealer_total:
            return "Player wins!"
        elif dealer_total > player_total:
            return "Dealer wins!"
        else:
            return "It's a tie!"
        
    def check_initial_blackjack(self, player_hand, dealer_hand):

        player_total = self.hand_total_with_ace_rules(player_hand)
        dealer_total = self.hand_total_with_ace_rules(dealer_hand)

        if dealer_total == 21 and len(dealer_hand) == 2:
            if player_total == 21 and len(player_hand) == 2:
                return "push"
            else:
                return "dealer_win"
        
        if player_total == 21 and len(player_hand) == 2:
            return "player_win"
        
        return None