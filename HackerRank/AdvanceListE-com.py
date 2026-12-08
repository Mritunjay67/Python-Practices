prices=[120,450,800,250,1200,90,500]
filtered_prices=[]

for p in prices:
    if p > 200:
        filtered_prices.append(p)
print(filtered_prices)

discounted_prices=[]
for f in filtered_prices:
    discounted_price = f * 0.9
    discounted_prices.append(discounted_price)
    print(discounted_prices)

discounted_prices.sort()
filtered_prices.sort()

print("Sorted Discounted Prices:", discounted_prices)
print("Max price:", max(discounted_prices))
print("Total Items:", len(filtered_prices))