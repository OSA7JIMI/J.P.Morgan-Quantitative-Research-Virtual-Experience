print('Training linear regression model...')

import pandas as pd
import numpy as np

df = pd.read_csv('Nat_Gas.csv')
n_seasons = 12

df['Season'] = np.tile(np.arange(1, n_seasons+1), len(df) // n_seasons + 1)[:len(df)]
df = pd.get_dummies(df, columns = ['Season']).reset_index()

from sklearn.linear_model import LinearRegression
X = df.drop(columns = ['Dates', 'Prices'])
y = df['Prices']
reg = LinearRegression().fit(X, y)

estimates = reg.predict(df.drop(columns = ['Dates', 'Prices']))

sse = ((estimates - df.Prices)**2).sum()
r2 = 1-sse/(np.var(df.Prices)*len(df))
mse = sse / len(df)
print(f'R^2: {round(r2,4)}')
print(f'MSE: {round(mse,4)}')

next_year = df.iloc[-12:].copy()
next_year['index'] += 12
projections = reg.predict(next_year.drop(columns = ['Dates', 'Prices']))
estimates = np.concatenate((estimates, projections))

import matplotlib.pyplot as plt
plt.plot(df.Prices)
plt.plot(estimates)

date_input = input('Date string (mm/dd/yy):' )
date = [int(d) for d in date_input.split('/')]
t = 12*(date[2] - 20) + date[0] -10
s = (date[0] + 3) %12

estimate = round(reg.coef_[0] * t + reg.coef_[s] + reg.intercept_, 5)
print(f'Estimated price on {date_input}: {estimate}')