"""Reproduce the rating model and validation metrics from nbaallelo.csv."""
import numpy as np, csv,json
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import log_loss
from sklearn.ensemble import HistGradientBoostingClassifier
from threadpoolctl import threadpool_limits
games=[];teams={}; margins=[]
for r in csv.DictReader(open('nbaallelo.csv')):
 y=int(r['year_id'])
 if y<1980 or r['_iscopy']=='1':continue
 a,b=float(r['elo_i']),float(r['opp_elo_i']);home={'A':-1,'H':1,'N':0}[r['game_location']]
 m=int(r['pts'])-int(r['opp_pts'])
 games.append([y,(a-b)/400,home,m>0])
 for k,e in [(r['fran_id'],a),(r['opp_fran'],b)]:
  if k not in teams or e>teams[k][0]:teams[k]=[round(e,2),y]
g=np.array(games); train=g[:,0]<2012
X,Y=g[:,1:3],g[:,3]
with threadpool_limits(limits=1):
 for model in [LogisticRegression(fit_intercept=False),HistGradientBoostingClassifier(random_state=10)]:
  model.fit(X[train],Y[train]);print(model,log_loss(Y[~train],model.predict_proba(X[~train])),model.score(X[~train],Y[~train]))
  if hasattr(model,'coef_'):weights=model.coef_[0].tolist()
print(train.sum(),(~train).sum(),weights)
json.dump([teams,weights],open('nba.json','w'))
