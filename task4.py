import pandas as pd
df = pd.read_csv('Loan_Data.csv')
bins = 10
bin_sides = []
for i in range(bins):
    bin_sides.append(df.fico_score.quantile(i/bins))
print(f'Lower bounds of bins: {bin_sides}')

def bin(x):
    bin = 0
    for b in bin_sides:
        if x >= b:
            bin+=1
        else:
            break
    return bin

print('Before quantization')
print()
print(df.head())

df.fico_score = df.fico_score.apply(lambda x: bin(x))
print('After quantization')
print()
print(df.head())