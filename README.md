# ClutchFactor

[Launch ClutchFactor ↗](https://aangell1.github.io/angell-labs/#clutch-factor)

Match peak NBA teams across eras and play out 10,000 games and playoff series.

Open index.html in a recent browser. No install, server or network access is required.

## How it works

Franchise peaks are the maximum pregame rating per franchise in 1980–2015. The model is fit without an intercept to keep neutral matchups symmetric. The playoff simulator treats each game as independent. The model cannot account for changes in rules across eras. Derived from FiveThirtyEight NBA Elo data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

[FiveThirtyEight NBA Elo · CC BY 4.0](https://github.com/fivethirtyeight/data/tree/master/nba-elo)

## Reproduce the model

Use Python 3.12 with numpy 1.26.4 and scikit-learn 1.5.1. Download [nbaallelo.csv](https://raw.githubusercontent.com/fivethirtyeight/data/master/nba-elo/nbaallelo.csv) into this directory and run `python3 train.py`. The script writes nba.json. The shipped app already embeds the ratings and coefficients at the start of its basketball logic.

On 5,018 games in seasons 2012–15, logistic regression had 0.6030 log loss versus 0.6040 for histogram gradient boosting. This is a model selection comparison on a shared validation window. A new holdout would be needed for an independent estimate. The simulator uses the simpler logistic model.
