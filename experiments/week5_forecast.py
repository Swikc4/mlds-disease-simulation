"""Separate Week 5 experiment. Original assignments are unchanged.
Run: python experiments/week5_forecast.py
Requires pandas, numpy, scikit-learn.
Historical numbers copied from assignments/Week_05_Visual_ML.ipynb.
"""
import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score, mean_absolute_error
from sklearn.ensemble import RandomForestClassifier

records = {
    'measles': ([13,17,47,17,5,0,0,0], [50,68,61,68,65,84,67,67]),
    'influenza': ([24,18,12,1,0,0,0,0], [6109,7711,9478,12074,12903,13287,12647,11622]),
    'covid_19': ([55,44,0,0,0,0,0,0], [1373182,2875294,4975905,5648740,5035610,3747626,2106639,1259908])
}
d = pd.DataFrame([(name,i+1,sim[i],real[i]) for name,(sim,real) in records.items() for i in range(8)], columns=['disease','week','simulation','real'])
g = d.groupby('disease')
d['real_index'] = 100*d.real/g.real.transform('first')
d['model_index'] = 100*d.simulation/g.simulation.transform('first')
d['lag'] = g.real_index.shift(1)
d['lag2'] = g.real_index.shift(2)
d['trend'] = d.lag-d.lag2
d['up'] = (d.real_index>d.lag).astype(int)
base = pd.get_dummies(d[['disease','week','model_index']], dtype=int)
train = d.week.between(2,6)
test = d.week>6
original = DecisionTreeClassifier(max_depth=3,random_state=42).fit(base[train],d.up[train])
print('Original tree:',accuracy_score(d.up[test],original.predict(base[test])))
print('Always not up:',accuracy_score(d.up[test],np.zeros(test.sum())))
# Rolling one-week-ahead forecasts: actual week 7 is available for week 8.
features = pd.concat([base,d[['lag','trend']]],axis=1)
tr = d.week.between(3,6)
for name,model in [('Lag tree',DecisionTreeClassifier(max_depth=2,random_state=42)),
                   ('Lag forest',RandomForestClassifier(n_estimators=200,max_depth=2,random_state=42))]:
    model.fit(features[tr],d.up[tr])
    print(name,accuracy_score(d.up[test],model.predict(features[test])))
print('Previous direction:',accuracy_score(d.up[test],(d.trend[test]>0).astype(int)))
original_lr = LinearRegression().fit(base[d.week<=6],d.real_index[d.week<=6])
print('Original LR MAE:',mean_absolute_error(d.real_index[test],original_lr.predict(base[test])))
print('Persistence MAE:',mean_absolute_error(d.real_index[test],d.lag[test]))
lr = LinearRegression().fit(features[tr],d.real_index[tr])
print('Lag LR MAE:',mean_absolute_error(d.real_index[test],lr.predict(features[test])))
print('Test labels:',d.up[test].tolist())
for week in (5,6):
    tr = d.week.between(3,week-1)
    te = d.week==week
    tree = DecisionTreeClassifier(max_depth=2,random_state=42).fit(features[tr],d.up[tr])
    print('Earlier week',week,'lag tree',accuracy_score(d.up[te],tree.predict(features[te])),
          'always down',accuracy_score(d.up[te],np.zeros(te.sum())))
