from django.db import models

class Game(models.Model):
    status = models.CharField(max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('in_progress', 'In Progress'),
            ('player_bust', 'Player Bust'),
            ('dealer_bust', 'Dealer Bust'),
            ('player_win', 'Player Win'),
            ('dealer_win', 'Dealer Win'),
            ('push', 'Push')
        ],
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)

class Hand(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='hands')
    owner = models.CharField(max_length=10, choices=[('player', 'Player'), ('dealer', 'Dealer')])
    cards_json = models.JSONField(default=list)
    total = models.IntegerField(default=0)
    is_bust = models.BooleanField(default=False)
    is_stand = models.BooleanField(default=False)
