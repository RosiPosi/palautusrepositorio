class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score += 1
        else:
            self.player2_score += 1

    def get_score(self):

        if self.player1_score == self.player2_score:
            return self.tie()

        if self.player1_score >= 4 or self.player2_score >= 4:
            return self.leader_winner()

        return self.both_scores()


    def tie(self):
        if self.player1_score == 0:
            score = "Love-All"
        elif self.player1_score == 1:
            score = "Fifteen-All"
        elif self.player1_score == 2:
            score = "Thirty-All"
        else:
            score = "Deuce"
        
        return score

    def leader_winner(self):
        score_difference = self.player1_score - self. player2_score

        if score_difference == 1:
            score = "Advantage player1"
        elif score_difference == -1:
            score = "Advantage player2"
        elif score_difference >= 2:
            score = "Win for player1"
        else:
            score = "Win for player2"

        return score

    def get_score_name(self, score):
        if score == 0:
            return "Love"
        elif score == 1:
            return "Fifteen"
        elif score == 2:
            return "Thirty"
        else:
            return "Forty"

    def both_scores(self):
        player1_score = self.get_score_name(self.player1_score)
        player2_score = self.get_score_name(self.player2_score)

        return player1_score + "-" + player2_score