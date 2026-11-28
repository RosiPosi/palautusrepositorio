Copilot Review comments:
Player names should be used consistently — tennis_game.py

won_point() only recognizes "player1" and awards every other name to player 2. The constructor names are ignored in scores and advantage/winner output.

Change this to use player1_name and player2_name, and reject or raise an error for unknown names.

Add tests for constructor names and invalid names — tennis_game_test.py

The current suite instantiates only "player1" and "player2", so this behavior is not covered.

Copilotin ehdotetut muutokset ovat hyviä testien kannalta, mutta se myös mainitsi asioita, jotka eivät tuota ongelmia. 

Copilotin katselmointi voi olla hyödyllinen, jos tekee jotain projektia itsekseen ja tarvitsee jonkun toisen katselmointiin. Se voi olla myös hyödyllinen, jos jokin on vahingossa unohtunut.

Mielestäni se ei maininnut mitään uutta paitsi jonkin puutteen tennis_game_test.py liittyen. En usko siltä jääneen mitään huomaamatta.

Uskon, että ihmisen kommentit olisivat olleet samanlaisia tai vähäisimpiä, sillä jos koodi toimii, ei yleensä tarkisteta koko koodia syvällisemmin. Kun on ihminen tuntuu kuitenkin, että asiat selitetään paremmin ja enemmän ihmiseltä ihmiselle. Copilotin kommentit ovat hieman kylmiä ja eivät selitä kovin tarkasti.
Tuntuu myös siltä, että kuuntelisin mielummin ihmisen kommenteja kuin agentin, koska ihminen tietää kontekstin paremmin ja on enemmän auktoriteettia.