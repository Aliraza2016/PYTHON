# step 1 - Create tuples for recipe details (fixed - cannot be changed)
pasta = ("Pasta arrabiata", "Italian", 20, "Medium")

print("Pasta Recipe:", pasta)
print("Name:", pasta[0])
print("Cuisine:", pasta[1])
print("Difficulty:", pasta[-1])
print()

# step 2 - slicing 
print("Pasta details (sliced):", pasta[1:3])
print()

# step 3 - Itoerate through a tuple
print("\nPasta Recipe detail:")
for detail in pasta:
    print(" -", detail)

print()

# step 4 - Create sets for ingreedients (no duplicates allowed)
pasta_ingredients = {"tomato", "garlic", "olive oil", "chilli", "pasta", "garlic"}

biryani_ingredients = {"rice", "chicken", "garlic", "onion", "tomato", "spice"}

print("\nPasta ingredients:", pasta_ingredients)
print("Total pasta ingredients:", len(pasta_ingredients))
print()

# step 5 - modify the set 
pasta_ingredients.add("parmesan")
pasta_ingredients.discard("chilli")
print("\nUpdated pasta ingredients:", pasta_ingredients)
print()

# step 6 - Set oprations 
all_ingredients = pasta_ingredients.union(biryani_ingredients)
common = pasta_ingredients.intersection(biryani_ingredients)
only_pasta = pasta_ingredients.difference(biryani_ingredients)

print("\nAll ingredients (union):", all_ingredients)
print("Common ingrdients (intersection):", common)
print("only in pasta (difference):", only_pasta)