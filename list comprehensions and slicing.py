my_list =[]

for value in range(1,11):
	my_list.append(value ** 2)

print(my_list)	


squares = [value**2 for value in range(1,11)]       # same Square using list comprehention 
print(squares)


# slicing

players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[2:])

players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[:4])

players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[-3:])


players = ['charles', 'martina', 'michael', 'florence', 'eli']

print("Here are the first three players on my team:")

for player in players[:3]:
	print(player.title())

print("\nHere are the last three players on my team:")

for player in players[-3:]:
	print(player.title())

my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods[:]

my_foods.append('cannoli')
friend_foods.append('ice cream')

print("My favorite foods are:")
print(my_foods)

print("My friends favorite foods are:")
print(friend_foods)

friend_foods = my_foods   # wrong approach . 

my_foods.append('cannoli')
friend_foods.append('ice cream')

print("My favorite foods are:")
print(friend_foods)

