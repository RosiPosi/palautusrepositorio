# NHL-kyselykielen syntaksi

Tässä projektissa kyselykielellä rakennetaan `matchers.py`-moduulin
`test(player)`-rajapinnan toteuttavia olioita. `QueryBuilder`
(`src/query_better.py`) tarjoaa ketjutettavan, ns. fluent-rajapinnan, jolla
rakennetaan useita olemassa olevia `matcher`-luokkia yhdeksi AND- tai
OR-rakenteeksi.

## Yleiskuvaus

```mermaid
flowchart LR
    A["QueryBuilder"] -->|"plays_in / has_at_least / has_fewer_than"| B["_matchers-lista"]
    C["one_of(matchers)"] --> D["Or"]
    B --> E["And"]
    B -. "ei listaelementtejä" .-> F["All"]
    D --> G["build()"]
    E --> G
    F --> G
    G --> H["Matcher"]
    H -->|"test(player)"| I["Statistics.matches"]
    I --> J["Pelaajalista"]
```

`Statistics.matches(matcher)` hakee listasta ne pelaajat, joille
`matcher.test(player)` palauttaa `True`. `Player`-olioilla on ainakin
attribuutit `name`, `team`, `goals`, `assists` sekä `points`-property.

## Luokka- ja rinnakkaisrakennelma

```mermaid
classDiagram
    class QueryBuilder {
        -_matchers
        +plays_in(team) QueryBuilder
        +has_at_least(value, attr) QueryBuilder
        +has_fewer_than(value, attr) QueryBuilder
        +one_of(*matchers) QueryBuilder
        +build() Matcher
    }

    class Matcher {
        <<interface>>
        +test(player) bool
    }

    class And {
        +test(player) bool
    }

    class Or {
        +test(player) bool
    }

    class All {
        +test(player) bool
    }

    class PlaysIn {
        +test(player) bool
    }

    class HasAtLeast {
        +test(player) bool
    }

    class HasFewerThan {
        +test(player) bool
    }

    QueryBuilder ..> And : build ilman or-lauseita
    QueryBuilder ..> Or : one_of
    QueryBuilder ..> All : build ilman ehtoja
    QueryBuilder ..> PlaysIn
    QueryBuilder ..> HasAtLeast
    QueryBuilder ..> HasFewerThan
    And ..|> Matcher
    Or ..|> Matcher
    All ..|> Matcher
    PlaysIn ..|> Matcher
    HasAtLeast ..|> Matcher
    HasFewerThan ..|> Matcher
```

## Fluent-metodien syntaksi

Kaikki `QueryBuilder`-metodit lisäävät ehdon sisäiseen `_matchers`-listaan ja
palauttavat saman olion, joten metodiä pystyy ketjuttamaan.

### `plays_in(team)`

Lisää `PlaysIn(team)`-ehdon. Matcheri vertailee pelaajan `team`-kentän
arvoa annettuun joukkueeseen.

```python
matcher = (
    QueryBuilder()
    .plays_in("NYR")
    .build()
)

new_york_rangers = stats.matches(matcher)
```

`matcher` on tässä tapauksessa `And(PlaysIn("NYR"))`.

### `has_at_least(value, attr)`

Lisää `HasAtLeast(value, attr)`-ehdon. Matcheri käyttää Pythonin
`getattr(player, attr)`-funktiota ja hyväksyy pelaajan, jos attribuutin arvo
on vähintään `value`.

```python
matcher = (
    QueryBuilder()
    .has_at_least(10, "goals")
    .build()
)
```

Esimerkki on yhtäpitävä vertailun `player.goals >= 10` kanssa.

### `has_fewer_than(value, attr)`

Lisää `HasFewerThan(value, attr)`-ehdon. Matcheri käyttää
`getattr(player, attr)`-funktiota ja hyväksyy pelaajan vain, jos attribuutin
arvo on pienempi kuin `value`.

```python
matcher = (
    QueryBuilder()
    .has_fewer_than(20, "goals")
    .build()
)
```

Esimerkki on yhtäpitävä vertailun `player.goals < 20` kanssa.

### `one_of(*matchers)`

Lisää `Or(*matchers)`-ehdon sisäiseen `QueryBuilder`-rakenteeseen.
Argumenttien tulee olla valmiita matcher-olioita, esimerkiksi muiden
`QueryBuilder`-kutsujen `.build()`-palautuksia. `Or.test(player)` palauttaa
`True`, kun vähintään yksi annettu matcheri hyväksyy pelaajan.

```python
phi_query = (
    QueryBuilder()
    .plays_in("PHI")
    .has_at_least(10, "assists")
    .has_fewer_than(10, "goals")
    .build()
)

edm_query = (
    QueryBuilder()
    .plays_in("EDM")
    .has_at_least(50, "points")
    .build()
)

matcher = (
    QueryBuilder()
    .one_of(phi_query, edm_query)
    .build()
)

matching_players = stats.matches(matcher)
```

Tässä yhdistelmä hyväksyy pelaajan, jos hän täyttää PHI-haun ehdot tai
EDM-haun ehdot. Jokaisen haun sisällä olevat ehdot yhdistyvät AND-logiikalla.

### `build()`

`build()` palauttaa lopullisen matcherin:

- Jos `_matchers`-listalla ei ole ehtoja, palautetaan `All()`.
- Muuten palautetaan `And(*self._matchers)`.

`And` hyväksyy pelaajan vain, kun kaikki sen sisältämät matcherit hyväksyvät
pelaajan. `Or` hyväksyy pelaajan, kun mikä tahansa sen sisältämä matcheri
hyväksyy pelaajan.

```python
empty_matcher = QueryBuilder().build()
all_players = stats.matches(empty_matcher)
```

Tyhjä builder ei siis suodata yhtään pelaajaa pois: `All.test(player)`
palauttaa aina `True`.

## Ketjutus ja AND/OR-sävellys

Ketjun peräkkäiset ehdot lisätään samaan `_matchers`-listaan ja ne kulkevat
`And(*self._matchers)`-rakenteeseen:

```python
matcher = (
    QueryBuilder()
    .plays_in("NYR")
    .has_at_least(10, "goals")
    .has_fewer_than(20, "goals")
    .build()
)
```

Rakenteen tulkitsetaan muodossa:

```text
plays_in("NYR")
AND has_at_least(10, "goals")
AND has_fewer_than(20, "goals")
```

OR lisätään yleensä `one_of`-metodilla ja se voidaan sisäkkäistää AND-rakenteen
kanssa:

```python
matcher = (
    QueryBuilder()
    .has_at_least(70, "points")
    .one_of(
        QueryBuilder().plays_in("COL").build(),
        QueryBuilder().plays_in("FLA").build(),
        QueryBuilder().plays_in("BOS").build(),
    )
    .build()
)
```

Tällöin vaatimuksena on vähintään 70 pistettä ja jokin joukkueista COL, FLA
tai BOS.

## Rakentamisen ja suodattamisen kulku

```mermaid
flowchart TD
    A["QueryBuilder()"] --> B["Fluent-metodit lisäävät matcher-ehtoja"]
    B --> C["build()"]
    C -->|"_matchers ei ole tyhjä"| D["And(*_matchers)"]
    C -->|"_matchers on tyhjä"| E["All()"]
    D --> F["Statistiikkasuodatin"]
    E --> F
    F["Statistics.matches(matcher)"] --> G["Jokainen Player"]
    G --> H["matcher.test(player)"]
    H -->|"True"| I["Lisää players-listaan"]
    H -->|"False"| J["Ohita pelaaja"]
    I --> K["Palauta lista"]
    J --> K
```

Esimerkiksi ketju

```python
matcher = (
    QueryBuilder()
    .plays_in("NYR")
    .has_at_least(10, "goals")
    .has_fewer_than(20, "goals")
    .build()
)

matches = stats.matches(matcher)
```

tuottaa aluksi `And(PlaysIn("NYR"), HasAtLeast(10, "goals"),
HasFewerThan(20, "goals"))`. `Statistics.matches` kutsuu tämän `test`-metodia
jokaiselle pelaajalle. `And.test` lopettaa heti ensimmäisellä epäonnistuneella
ehdolla ja palauttaa `True` vain, jos kaikki ehdot toteutuvat.

## Uudelleen käytettävät matcherit

Kyselyrakentaja käyttää suoraan seuraavia `src/matchers.py`-luokkia:

| Luokka | Käyttö QueryBuilderissa |
|---|---|
| `And` | Yhdistää ketjun normaalit ehdot; käytetään `build()`-palautuksessa, kun `_matchers` ei ole tyhjä |
| `Or` | Yhdistää `one_of(*matchers)`-argumentit |
| `All` | Käytetään `build()`-palautuksena, kun builderille ei lisätä ehtoja |
| `PlaysIn` | Lisätään `plays_in(team)`-metodissa |
| `HasAtLeast` | Lisätään `has_at_least(value, attr)`-metodissa |
| `HasFewerThan` | Lisätään `has_fewer_than(value, attr)`-metodissa |

`Not` ei ole käytössä yhdenkään `QueryBuilder`-metodin sisällä, mutta se on
olemassa ja kelvollinen suorassa matcheri-käytössä. Esimerkiksi
`Not(HasAtLeast(2, "goals"))` kääntää annetun matcherin tuloksen.
