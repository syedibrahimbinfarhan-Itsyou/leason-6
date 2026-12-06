#part 1
#how much harvest in each field

field_1=120
field_2=85
field_3=60

#part2
#calculate the total

total=field_1+field_2+field_3
avg=total/3

#part 3
#print the values

print("total: ",total)
print("avrage: ",avg)

#part 4
#pack the harvest by 25kg

bags=total/25
leftover=total%25
print("bags: ",bags)
print("leftover: ",leftover)

#part 5
#compare with last year

last_year=500
print("better that last year?: ",total>last_year)
print("same as last year?: ",total==last_year)
print("almost same as last year?: ",total>=last_year)

#part 6
#updating the total with bonus and seed reserve

total+=30
print("total after bonus: ",total)

#subtracting seed reserve

total-=15
print("total after seed reserve: ",total)

#final bag count

bag=total/25
print("final bag count: ",bag)