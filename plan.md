## Plan: Django Blackjack MVP

Build a greenfield Django site with PostgreSQL, starting with Blackjack as the first game. The first version should be simple to ship, but the backend should be structured so future card games can reuse the same project foundation. For the UI, start with server-rendered Django templates, then add htmx or a richer frontend later if the gameplay flow feels too static.

**Phases**

1. Project foundation and environment setup.
2. Accounts, guest access, and player state.
3. Blackjack data model and rules engine.
4. Server-rendered gameplay screens.
5. Stats, balance tracking, and testing.
6. Extension points for future games.

**Detailed steps**

1. Set up the Django project skeleton and PostgreSQL configuration. Create the Django project, configure settings for development and production, wire PostgreSQL through environment variables, and add a `.env.example` so local setup is repeatable. Keep the project layout ready for multiple apps, for example `accounts`, `blackjack`, and a shared `core` or `games` app if the project later grows.
2. Add auth plus guest play, so anonymous users can try the game and signed-in users can keep stats and balances. Use Django auth for registered users, add a guest session path that can play immediately, and define how guest state is stored. Decide whether guest balances stay only in the browser session or are persisted for the current visit so the player can refresh without losing progress.
3. Model the Blackjack data cleanly, with session, bet, hand, and card records. Create a `BlackjackGameSession`-style record for each round or table state, a bet field for the current stake, hand records for player and dealer, and card records or a deck snapshot for the dealt cards. Store enough information to reconstruct a round for debugging and stats, but do not overbuild a universal card-game schema yet.
4. Implement the Blackjack rules engine separately from the views, including deck handling, scoring, dealer logic, and advanced moves like split, double down, insurance, and surrender. Put the rules in a service or engine module instead of the view layer, so the game logic can be tested without HTTP. Include deck generation, shuffle behavior, ace valuation, blackjack detection, bust detection, dealer hit rules, split-hand handling, double-down constraints, insurance eligibility, surrender timing, and final hand comparison.
5. Build the first UI with Django templates and simple request/response flows. Add pages for a lobby or home screen, starting a new game, placing a bet, showing the current hand, and showing the round result. Use clear buttons or forms for hit, stand, split, double down, insurance, and surrender, and make sure the UI reflects which actions are currently valid. Keep the first version plain and readable so it can be improved later without changing the backend flow.
6. Add fake-chip balance tracking and basic win/loss/push stats. Track a starting chip balance, deduct the bet when a round begins, pay out winnings when the player wins, and restore or adjust chips correctly on a push or surrender. Record simple stats such as games played, wins, losses, pushes, blackjacks, and busts so the site feels like a real game instead of only a demo.
7. Cover the rules and gameplay flow with tests, especially ace handling, invalid moves, and bet resolution. Write unit tests for the engine and integration tests for the main web flow. Verify edge cases like soft 17, blackjack on the initial deal, split behavior, invalid move ordering, dealer busts, repeated submissions, and balance updates after each round.
8. Leave extension points for future card games without over-generalizing the first version. Keep shared pieces like authentication, player stats, and any generic card/deck helpers reusable, but avoid designing a full game framework until a second game actually needs it. The goal is to make adding poker, roulette, or another card game straightforward later without slowing Blackjack now.

**Relevant files**

- `manage.py` - Django project entry point.
- `config/settings.py` or `config/settings/` - environment-specific configuration, especially PostgreSQL and auth settings.
- `config/urls.py` - top-level routes for the site and game pages.
- `accounts/` - login, logout, signup, and guest/account bridging.
- `blackjack/models.py` - session, bet, hand, card, and balance-related persistence.
- `blackjack/engine.py` or `blackjack/services.py` - game rules, hand scoring, dealer logic, and move validation.
- `blackjack/views.py` - request handling for starting a round, making moves, and showing results.
- `blackjack/templates/` - server-rendered UI for the game.
- `tests/blackjack/` - engine tests and gameplay flow tests.

**Verification**

1. Run Django migrations against PostgreSQL and confirm the project boots cleanly with the database connected.
2. Play through a guest round and a signed-in round to verify the same Blackjack flow works for both paths.
3. Validate the engine with tests for aces, blackjack, busts, dealer play, split, double down, insurance, and surrender.
4. Confirm invalid actions are rejected cleanly, such as hitting after stand or trying to reuse a finished round.
5. Check that chip balances and stats update correctly after win, loss, push, blackjack, and surrender outcomes.

**Decisions already narrowed down**

- Blackjack is the first and only game for now.
- Guests and registered users should both be supported.
- Betting will use variable fake chips, not real money.
- The first frontend should stay simple, with room to improve later.
- The first Blackjack version should support the common advanced moves from the start.

**Recommended next choice**

- If you want the fastest path, start with Django templates now and add htmx later only if the UI feels too static.
- If you want a more app-like experience early, plan for JSON endpoints alongside templates.
