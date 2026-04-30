from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .models import Game, Hand
from .services.blackjack import BlackjackService

def _deck_key(game_id):
    return f"blackjack_deck_{game_id}"

def home(request):
    return render(request, 'index/home.html')

def new_game(request):
    blackjack_service = BlackjackService()
    blackjack_service.create_shuffled_deck()
    player_cards, dealer_cards = blackjack_service.deal_initial_hands()

    game = Game.objects.create(status="in_progress")
    Hand.objects.create(
        game=game,
        owner="player",
        cards_json=player_cards,
        total=blackjack_service.hand_total_with_ace_rules(player_cards),
    )
    Hand.objects.create(
        game=game,
        owner="dealer",
        cards_json=dealer_cards,
        total=blackjack_service.hand_total_with_ace_rules(dealer_cards),
    )

    blackjack_result = blackjack_service.check_initial_blackjack(player_cards, dealer_cards)
    if blackjack_result:
        status_map = {
            "player_win": "player_win",
            "dealer_win": "dealer_win",
            "push": "push"
        }
        game.status = status_map.get[blackjack_result]
        game.finished_at = timezone.now()
        game.save()

    request.session[_deck_key(game.id)] = blackjack_service.deck
    request.session.modified = True
    
    return redirect("game_view", game_id=game.id)

def hit(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    player_hand = game.hands.get(owner="player")

    deck = request.session.get(_deck_key(game_id))
    if not deck:
        return HttpResponse("Game not found or session expired.", status=400)
    
    blackjack_service = BlackjackService()
    blackjack_service.deck = deck

    new_card = blackjack_service.player_hit(player_hand.cards_json)
    player_hand.cards_json = new_card
    player_hand.total = blackjack_service.hand_total_with_ace_rules(player_hand.cards_json)
    player_hand.save()

    request.session[_deck_key(game_id)] = blackjack_service.deck
    request.session.modified = True

    if player_hand.total > 21:
        game.status = "player_bust"
        game.finished_at = timezone.now()
        game.save(update_fields=["status", "finished_at"])

    return redirect("game_view", game_id=game.id)

def stand(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    player_hand = game.hands.get(owner="player")
    dealer_hand = game.hands.get(owner="dealer")

    deck = request.session.get(_deck_key(game_id))
    if not deck:
        return HttpResponse("Game not found or session expired.", status=400)
    
    blackjack_service = BlackjackService()
    blackjack_service.deck = deck

    dealer_hand.cards_json = blackjack_service.dealer_play(dealer_hand.cards_json)
    dealer_hand.total = blackjack_service.hand_total_with_ace_rules(dealer_hand.cards_json)
    dealer_hand.save()

    result = blackjack_service.settle_game(player_hand.cards_json, dealer_hand.cards_json)

    status_map = {
        "Player wins!": "player_win",
        "Dealer wins!": "dealer_win",
        "It's a tie!": "tie"
    }

    game.status = status_map.get(result, "in_progress")
    game.finished_at = timezone.now()
    game.save()

    request.session.pop(_deck_key(game.id), None)

    return redirect("game_view", game_id=game.id)

def game_view(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    player_hand = game.hands.get(owner="player")
    dealer_hand = game.hands.get(owner="dealer")

    return render(
        request,
        "index/game.html",
        {
            "game": game,
            "player_hand": player_hand,
            "dealer_hand": dealer_hand
        },
    )