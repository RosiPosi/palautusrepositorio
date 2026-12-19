from mcp.server import MCPServer
from statistics import Statistics
from matchers import And, HasAtLeast, PlaysIn
from player_reader import PlayerReader


class QueryBuilder:
    def __init__(self) -> None:
        self._matchers: list[PlaysIn | HasAtLeast] = []

    def plays_in(self, team: str) -> QueryBuilder:
        self._matchers.append(PlaysIn(team))
        return self

    def has_at_least(self, value: int, attribute: str) -> QueryBuilder:
        self._matchers.append(HasAtLeast(value, attribute))
        return self

    def build(self) -> And:
        return And(*self._matchers)


URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return all players belonging to the given team."""
    return [str(player) for player in stats.team(team)]


@mcp.tool()
def query_players(team: str, min_goals: int, min_assists: int) -> str:
    """Return players matching a team and minimum goals and assists."""
    matcher = (
        QueryBuilder()
        .plays_in(team)
        .has_at_least(min_goals, "goals")
        .has_at_least(min_assists, "assists")
        .build()
    )
    return "\n".join(str(player) for player in stats.matches(matcher))


if __name__ == "__main__":
    mcp.run()
