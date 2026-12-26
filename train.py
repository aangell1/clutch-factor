"""Fit historical baselines and verify the parameters shipped in index.html."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss, log_loss
from threadpoolctl import threadpool_limits


def dataset(source):
    games, peaks = [], {}
    for row in csv.DictReader(source):
        year = int(row['year_id'])
        if year < 1980 or year > 2015 or row['_iscopy'] == '1':
            continue
        home = {'A': -1, 'H': 1, 'N': 0}[row['game_location']]
        a, b = float(row['elo_i']), float(row['opp_elo_i'])
        won = int(row['pts']) > int(row['opp_pts'])
        games.append([year, (a - b) / 400, home, won])
        # Peaks populate the what-if selector. They never enter training features.
        for name, rating in [(row['fran_id'], a), (row['opp_fran'], b)]:
            if name not in peaks or rating > peaks[name][0]:
                peaks[name] = [rating, year]
    return np.array(games), {k: [round(v, 2), y] for k, (v, y) in peaks.items()}


def fit(games):
    train = games[:, 0] < 2012
    x, y = games[:, 1:3], games[:, 3]
    print(f"Training games {train.sum()}, validation games {(~train).sum()}")
    linear = LogisticRegression(fit_intercept=False)
    for model in [linear, HistGradientBoostingClassifier(random_state=10)]:
        model.fit(x[train], y[train])
        p = model.predict_proba(x[~train])[:, 1]
        truth = y[~train]
        print(type(model).__name__, f"accuracy {model.score(x[~train], truth):.4f}",
              f"log loss {log_loss(truth, p):.4f}", f"Brier {brier_score_loss(truth, p):.4f}")
    return linear.coef_[0].tolist()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', nargs='?', default='nbaallelo.csv')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    with open(args.csv, encoding='utf8') as data:
        games, peaks = dataset(data)
    with threadpool_limits(limits=1):
        weights = fit(games)
    Path('nba.json').write_text(json.dumps([peaks, weights], indent=2))
    if args.verify:
        page = Path(__file__).with_name('index.html').read_text()
        table = page.split('const [teams, w] = ', 1)[1].split(';', 1)[0]
        expected, coef = json.loads(table)
        if peaks != expected:
            raise ValueError('Franchise peaks differ from the demo')
        np.testing.assert_allclose(weights, coef, atol=1e-6)
        print('Verified the deployed table and model coefficients')
