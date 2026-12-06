names = ['mithil','rocky','reza','rezon', 'shojib']

def greetings (n):
	for i in n:
		print(f"Hi {i}, you are one of my good friend!")
	
		
greetings(names)

print("\n\t-------------")

motorcycles = ['honda', 'yamaha', 'suzuki']

print (motorcycles)

motorcycles[0] = "ducati"

print(motorcycles)

motorcycles.insert(2, 'ktm')   # Changes the original list
print(motorcycles)

# Deleting by using del statement and pop method (by knowing the position.)

del motorcycles[1]   # Changes the original list
print(motorcycles)


popped_motorcycle = motorcycles.pop()
print(popped_motorcycle)


# Deleting by using remove method (by not knowing the position, just knowing the value.)

motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print("\n\t", motorcycles)

not_liked = "suzuki"
motorcycles.remove(not_liked)
print(f"\t{not_liked} is removed.")    # not storing like pop mehtod. Thats why we can go with this approach. 
print(f"\t {motorcycles} collection i love.")



