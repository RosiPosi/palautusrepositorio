Copilot Review comments:
Player names should be used consistently — tennis_game.py

won_point() only recognizes "player1" and awards every other name to player 2. The constructor names are ignored in scores and advantage/winner output.

Change this to use player1_name and player2_name, and reject or raise an error for unknown names.

Add tests for constructor names and invalid names — tennis_game_test.py

The current suite instantiates only "player1" and "player2", so this behavior is not covered.

