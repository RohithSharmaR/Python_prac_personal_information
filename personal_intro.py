print("Welcome to the Personal Introduction Program!")
print("----------------------------------------------")

# Collect user information
name = input("Enter your name: ").strip().title()
age = int(input("Enter your age: ").strip())
city = input("Enter your city: ").strip().title()
hobby = input("Enter your favorite hobby: ").strip().title()
foods_input = input("Enter your favorite foods (comma-separated): ")

# Convert foods to list
favorite_foods = [food.strip().title() for food in foods_input.split(",")]

# Display welcome message
print("\n✨ Welcome Message ✨")
print(f"Hello {name}!")
print(f"You are {age} years old and live in {city}.")
print(f"Your favorite hobby is {hobby}.")
print("Your favorite foods are:")

for food in favorite_foods:
    print(f"- {food}")

print("\nThank you for using the program! 😊")