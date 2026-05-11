print('Training logistic regression model...')
import pandas as pd
df = pd.read_csv('Loan_Data.csv')

from sklearn.linear_model import LogisticRegression
X = df.drop(columns = ['customer_id', 'default'])
y = df['default']
reg = LogisticRegression(max_iter = 300).fit(X, y)

df['preds'] = reg.predict(X)
print(f'Accuracy: {100 * len(df[df.default==df.preds]) / len(df)}%')

import math
import numpy as np

def default_prob(loan):
    coef_ = reg.coef_[0]
    intercept_ = reg.intercept_[0]

    log_odds = np.dot(loan, coef_) + intercept_
    x = math.e**log_odds
    p = x/(1+x)
    return round(p,6)

data = input('Loan information: ')
data = [float(d) for d in data.split(' ')]
loan = np.array(data)
prob = default_prob(loan)
print(f'Probability of default: {prob}')

exp_loss = 0

if prob > 0.5:
    exp_loss = 0.9*loan[1]

print(f'Expected loss: {exp_loss}')