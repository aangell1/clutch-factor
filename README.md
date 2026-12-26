# ClutchFactor

[Launch ClutchFactor ↗](https://aangell1.github.io/angell-labs/#clutch-factor)

Match peak NBA teams across eras and play out 10,000 games and playoff series.

Open index.html in a recent browser. No install, server or network access is required.

![Interactive demo](preview.jpg)

## How it works

Franchise peaks are the maximum pregame rating per franchise in 1980–2015. The model is fit without an intercept to keep neutral matchups symmetric. The playoff simulator treats each game as independent. The model cannot account for changes in rules across eras. Derived from FiveThirtyEight NBA Elo data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

[FiveThirtyEight NBA Elo · CC BY 4.0](https://github.com/fivethirtyeight/data/tree/master/nba-elo)

## A reproducible matchup

Choose the 1996 Bulls and 2015 Warriors, neutral court and seed 42. Side A has a 55.8% chance in game one. The exact series probability is 62.4%. The seeded simulation returns 62.9%. Move the seed and only the sampled results should move.

## What is the next game worth?

Pick the same franchise on both sides with neutral court and matching adjustments. Click row 0, column 3 in the score grid. Side A must win four straight fair games. The exact chance is 6.25%. Move to 3–3 and the next game decides the series.

Each cell conditions on a different starting score (a, b). The next game's venue uses the index a + b, so moving to a later state preserves the 2–2–1–1–1 schedule. The displayed swing is the difference in eventual series probability between winning and losing the next game.

The tests use the law of total probability at all 16 live scores under all three venue settings. They also verify that a deciding game puts all remaining probability on a seven-game series. The final length table counts games already played.

## Two ways to answer the same question

The logistic model uses the Elo difference divided by 400 and a court indicator of −1, 0 or 1. The court schedule follows 2–2–1–1–1 when either team has home advantage. Rest and injuries across games are held fixed. Missing starters subtract a hypothetical 55 rating points each.

The exact solver starts with unit probability at (0, 0). From score (a, b), it sends a fraction p to (a+1, b) and the remainder to (a, b+1). Scores with four wins absorb probability. This uses 16 transient states. A separate simulator samples 10,000 paths and counts terminal scores. For two equal neutral teams, the respective probabilities of four, five, six and seven games are 12.5%, 25%, 31.25% and 31.25%.

## Model selection

| Model | Accuracy | Log loss ↓ | Brier score ↓ |
| --- | ---: | ---: | ---: |
| Logistic regression | 66.58% | 0.6030 | 0.2083 |
| Histogram gradient boosting | 66.60% | 0.6040 | 0.2087 |

Training uses 37,268 games in the 1980–2011 seasons. Validation uses 5,018 later games. Duplicate team-perspective rows are excluded. Only the pregame ratings enter the features. Peak ratings populate the matchup picker, so the peak matchup experiment is separate from the historical evaluation. The small differences do not establish statistical superiority.

From the repository root, reproduce both fits and verify the embedded browser parameters.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
curl -fL https://raw.githubusercontent.com/fivethirtyeight/data/master/nba-elo/nbaallelo.csv -o nbaallelo.csv
python train.py --verify
```

The command also writes nba.json for inspection. The browser does not download the data.

## Development

The standalone page includes its styles, data and JavaScript. Look between the ENGINE START and ENGINE END comments in [index.html](index.html) for the calculation exercised by [the tests](engine.test.cjs). Run the following from the repository root with Node.js 22 or later.

```sh
node --test engine.test.cjs
```

GitHub Actions runs these tests on pushes and pull requests. The [portfolio browser suite](https://github.com/aangell1/angell-labs/blob/main/smoke.cjs) exercises the embedded version. The portfolio uses a published snapshot, so changing this repository alone does not update the live demo.
