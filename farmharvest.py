field1 = 120
field2 = 40
field3 = 180
field4 = 90
field5 = 100

Total = field1 + field2 + field3 + field4 + field5
average = Total/5

print("total harvest : ",Total, "Kg")
print("average  harvest : ",average, "Kg")

price_per_kg = 15
TotalEarnings = Total * 15
print("Total Earnings : ", TotalEarnings)

Bags = Total // 25
leftoverGrain = Total % 15

print("Full bags paked of 25kg are :",Bags)
print("left over Grains : ",leftoverGrain)

last_year_harvest = 500
print("Better than last year?", Total> last_year_harvest)
print("Same as last year : ", Total == last_year_harvest)

Total -=15
print("Total harvest after removing seed for nexr year : ",Total)
Bags =Total//25
print("Final bags packed : ",Bags)