cars = ['bmw', 'audi', 'toyota', 'subaru']
cars.sort()
cars.sort(reverse=True)
print("\n\t", cars, "{using sort method}")


motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']

print("\n\t", "Reversed motorcycle are ", sorted(motorcycles, reverse=True), "{using sorted method}")    
print("\n------------------------")
print("\n\t", motorcycles ,"{using sorted function}")     # Didn't change the original one. 
print("\n\t", "Reversed motorcycle are ", sorted(motorcycles, reverse=True) , "{using sorted function}")   


