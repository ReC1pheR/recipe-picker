
# Recipe Picker for Ed Joyce

# Written by Tim Stover

# May 2026

import os
import sqlite3


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "recipes.db")


def create_connection():
    """Create and return a connection to the recipe database."""
    return sqlite3.connect(DB_NAME)


def get_all_recipes(cursor):
    """Return all recipes ordered by name."""
    cursor.execute("""
        SELECT id, name, cuisine, dietary_type, prep_time
        FROM recipes
        ORDER BY name
    """)
    return cursor.fetchall()


def search_recipes_by_name(cursor, keyword):
    """Return recipes with names matching the entered keyword."""
    cursor.execute("""
        SELECT id, name, cuisine, dietary_type, prep_time
        FROM recipes
        WHERE name LIKE ?
        ORDER BY name
    """, (f"%{keyword}%",))
    return cursor.fetchall()


def filter_by_cuisine(cursor, cuisine):
    """Return recipes matching the entered cuisine."""
    cursor.execute("""
        SELECT id, name, cuisine, dietary_type, prep_time
        FROM recipes
        WHERE cuisine LIKE ?
        ORDER BY name
    """, (f"%{cuisine}%",))
    return cursor.fetchall()


def filter_by_dietary_type(cursor, dietary_type):
    """Return recipes matching the entered dietary type."""
    cursor.execute("""
        SELECT id, name, cuisine, dietary_type, prep_time
        FROM recipes
        WHERE dietary_type LIKE ?
        ORDER BY name
    """, (f"%{dietary_type}%",))
    return cursor.fetchall()


def filter_by_prep_time(cursor, max_prep_time):
    """Return recipes with prep times less than or equal to the entered time."""
    cursor.execute("""
        SELECT id, name, cuisine, dietary_type, prep_time
        FROM recipes
        WHERE prep_time <= ?
        ORDER BY prep_time, name
    """, (max_prep_time,))
    return cursor.fetchall()


def get_recipe_ingredients(cursor, recipe_id):
    """Return the ingredients and quantities for a selected recipe."""
    cursor.execute("""
        SELECT ingredients.name, recipe_ingredients.quantity
        FROM recipe_ingredients
        JOIN ingredients
            ON recipe_ingredients.ingredient_id = ingredients.id
        WHERE recipe_ingredients.recipe_id = ?
        ORDER BY ingredients.name
    """, (recipe_id,))
    return cursor.fetchall()


def get_recipe_instructions(cursor, recipe_id):
    """Return the recipe name and instructions for a selected recipe."""
    cursor.execute("""
        SELECT name, instructions
        FROM recipes
        WHERE id = ?
    """, (recipe_id,))
    return cursor.fetchone()


def display_recipes(recipes):
    """Display a list of recipes."""
    if not recipes:
        print("\nNo recipes found.\n")
        return

    print("\nRecipes:")
    print("-" * 72)

    for recipe in recipes:
        recipe_id, name, cuisine, dietary_type, prep_time = recipe

        print(f"ID: {recipe_id}")
        print(f"Name: {name}")
        print(f"Cuisine: {cuisine}")
        print(f"Dietary Type: {dietary_type}")
        print(f"Prep Time: {prep_time} minutes")
        print("-" * 72)

    print()


def display_ingredients(ingredients):
    """Display ingredients for a selected recipe."""
    if not ingredients:
        print("\nNo ingredients found for that recipe.\n")
        return

    print("\nIngredients:")
    print("-" * 40)

    for name, quantity in ingredients:
        print(f"{name}: {quantity}")

    print("-" * 40)
    print()


def show_recipe_details(cursor):
    """Ask the user for a recipe ID and display its ingredients and instructions."""
    try:
        recipe_id = int(input("Enter recipe ID: ").strip())
    except ValueError:
        print("\nPlease enter a valid number.\n")
        return

    recipe_info = get_recipe_instructions(cursor, recipe_id)

    if not recipe_info:
        print("\nRecipe not found.\n")
        return

    name, instructions = recipe_info
    ingredients = get_recipe_ingredients(cursor, recipe_id)

    print(f"\nRecipe: {name}")
    display_ingredients(ingredients)

    print("Instructions:")
    print("-" * 40)
    print(instructions)
    print("-" * 40)
    print()


def print_menu():
    """Display the main menu."""
    print("Recipe Picker App")
    print("1. View all recipes")
    print("2. Search recipes by name")
    print("3. Filter by cuisine")
    print("4. Filter by dietary type")
    print("5. Filter by max prep time")
    print("6. View recipe ingredients and instructions")
    print("7. Exit")


def main():
    """Run the recipe picker application."""
    conn = create_connection()
    cursor = conn.cursor()

    while True:
        print_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            recipes = get_all_recipes(cursor)
            display_recipes(recipes)

        elif choice == "2":
            keyword = input("Enter recipe name keyword: ").strip()
            recipes = search_recipes_by_name(cursor, keyword)
            display_recipes(recipes)

        elif choice == "3":
            cuisine = input("Enter cuisine type: ").strip()
            recipes = filter_by_cuisine(cursor, cuisine)
            display_recipes(recipes)

        elif choice == "4":
            dietary_type = input(
                "Enter dietary type (Vegan, Vegetarian, Non-Vegetarian): "
            ).strip()
            recipes = filter_by_dietary_type(cursor, dietary_type)
            display_recipes(recipes)

        elif choice == "5":
            try:
                max_prep_time = int(
                    input("Enter maximum prep time in minutes: ").strip()
                )
                recipes = filter_by_prep_time(cursor, max_prep_time)
                display_recipes(recipes)
            except ValueError:
                print("\nPlease enter a valid number.\n")

        elif choice == "6":
            show_recipe_details(cursor)

        elif choice == "7":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice. Please select a number from 1 to 7.\n")

    conn.close()


if __name__ == "__main__":
    main()