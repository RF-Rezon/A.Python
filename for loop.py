magicians = ['alice', 'david', 'carolina']
for magician in magicians:
	print(magician.title() + ", that was a great trick!")
	print("I can't wait to see your next trick, " + magician.title() + ".\n")   # a great trick.

print("\t-----------------------------------------\n")

for magician in magicians:
	print(magician.title() + ", that was a great trick!")
	print("I can't wait to see your next trick, " + magician.title() + ".\n")

print("Thank you everyone, that was a great magic show!")

print("\t-----------------------------------------\n")


pizzas = ["Pepperoni","  Quattro Stagioni","Margherita"]
new_pizza=[]
for pizza in pizzas:
	new_pizza.append(pizza.strip().lower().title())
	
for each_pizza in new_pizza:
	print(f"I love {each_pizza}.")
	
print("I really love pizza!")

