def contract_value(injects, withdraws, rate, max_volume, storage_cost):
    cash = 0
    current_volume = 0
    storage = []
    
    for i in injects:
        if current_volume + gas_amount > max_volume:
            print(f'Storage full, unable to inject on {i}')
        else:
            current_volume += gas_amount
            cash -= gas_amount*injects[i]
            cash -= rate
        storage.append(int(i.split('/')[0]))

    i = 0
    for w in withdraws:
        if current_volume == 0:
            print(f'Storage empty, unable to withdraw on {w}')
        else:
            current_volume -= gas_amount
            cash += gas_amount*withdraws[w]
            cash -= rate
            cash -= storage_cost * (int(w.split('/')[0]) - storage[i])
            i+=1
    return cash

# sample inputs
gas_amount = 1000000
injects = {'05/01/20': 10, '06/01/20': 10.5}
withdraws = {'11/01/20': 12, '12/01/20': 12.5}
rate = 10000 # per 1mil injection/withdrawal
max_volume = 10000000
storage_cost = 100000 # per month

print(contract_value(injects, withdraws, rate, max_volume, storage_cost))