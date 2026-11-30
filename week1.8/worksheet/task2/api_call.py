
import httpx

base_url = "https://dummyjson.com/"

# Question 2: Snack recipes
response = httpx.get(base_url + "recipes/meal-type/snack")
recipes = response.json()

print("Q2:")
for recipe in recipes["recipes"]:
    print(recipe["name"], "-", recipe["difficulty"])

# Question 4: Products mentioning apple
response = httpx.get(base_url + "products/search?q=apple")
products = response.json()

print("\nQ4:")
print("Total products:", products["total"])

# Question 7: Likes on post 5
response = httpx.get(base_url + "posts/5")
post = response.json()

print("\nQ7:")
print("Likes:", post["reactions"]["likes"])
