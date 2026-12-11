#part 1
#team points for each team
team1 = 120
team2 = 95
team3 = 140
team4 = 110
team5 = 85
 
#part 2
#calculate and print total and average points
total = team1 + team2 + team3 + team4 + team5
average = total / 5
 
print("Total points       :", total)
print("Average per team   :", average)
 
#give 2 stars for reward for each point scored
stars_per_point = 2
reward_stars = total * stars_per_point
print("Total reward stars :", reward_stars)
 
#part 3 
#put reward stars in boxes of 25 stars
boxes = reward_stars // 25
leftover = reward_stars % 25
 
print("Full boxes packed  :", boxes)
print("Leftover stars     :", leftover)
 
#part 4
#compare with last week
last_week = 500
 
print("Better than last week? :", total > last_week)
print("Same as last week?     :", total == last_week)
print("At least as good?      :", total >= last_week)
 
#part 5
#give bonus points and subtract points for missed tasks
total += 30
print("After bonus points :", total)
 
#subtract points for missed tasks
total -= 15
print("After missed tasks :", total)
 
# final box count
reward_stars = total * stars_per_point
boxes = reward_stars // 25
 
print("Final boxes packed :", boxes)