
#Recipe Picker for Ed Joyce
#Written by Tim Stover 
#May 2026

import sqlite3

DB_NAME = "recipes.db"


def create_connection():
    conn = sqlite3.connect(DB_NAME)
    return conn


def drop_tables(cursor):
    cursor.execute("DROP TABLE IF EXISTS recipe_ingredients")
    cursor.execute("DROP TABLE IF EXISTS recipes")
    cursor.execute("DROP TABLE IF EXISTS ingredients")


def create_tables(cursor):
    cursor.execute("""
        CREATE TABLE recipes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            cuisine TEXT NOT NULL,
            dietary_type TEXT NOT NULL,
            prep_time INTEGER NOT NULL,
            instructions TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE ingredients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)

    cursor.execute("""
        CREATE TABLE recipe_ingredients (
            recipe_id INTEGER NOT NULL,
            ingredient_id INTEGER NOT NULL,
            quantity TEXT,
            PRIMARY KEY (recipe_id, ingredient_id),
            FOREIGN KEY (recipe_id) REFERENCES recipes(id),
            FOREIGN KEY (ingredient_id) REFERENCES ingredients(id)
        )
    """)


def insert_sample_data(cursor):
    recipes = [
        (
            "Spaghetti Marinara",
            "Italian",
            "Vegetarian",
            30,
            "Boil pasta. Heat marinara sauce. Combine and serve."
        ),
        (
            "Chicken Stir Fry",
            "Chinese",
            "Non-Vegetarian",
            25,
            "Cook chicken. Stir fry vegetables. Add sauce and serve over rice."
        ),
        (
            "Veggie Tacos",
            "Mexican",
            "Vegan",
            20,
            "Cook vegetables and beans. Fill tortillas. Add toppings and serve."
        ),
        (
            "Greek Salad",
            "Greek",
            "Vegetarian",
            15,
            "Chop vegetables, mix with feta and olives, then dress the salad."
        ),
        (
            "Beef Burrito Bowl",
            "Mexican",
            "Non-Vegetarian",
            35,
            "Cook beef and rice. Assemble bowl with beans, salsa, and toppings."
        ),
        (
            "Lentil Soup",
            "Middle Eastern",
            "Vegan",
            40,
            "Simmer lentils with vegetables and spices until tender."
        ),
        (
            "Pancakes",
            "American",
            "Vegetarian",
            20,
            "Mix batter, pour on griddle, flip when bubbly, and serve warm."
        ),
        (
            "Avocado Toast",
            "American",
            "Vegan",
            10,
            "Toast bread, mash avocado, season, and spread on toast."
        )
    ]

    cursor.executemany("""
        INSERT INTO recipes (name, cuisine, dietary_type, prep_time, instructions)
        VALUES (?, ?, ?, ?, ?)
    """, recipes)

    ingredients = [
        ("spaghetti",),
        ("marinara sauce",),
        ("garlic",),
        ("olive oil",),
        ("chicken",),
        ("broccoli",),
        ("soy sauce",),
        ("rice",),
        ("bell pepper",),
        ("tortilla",),
        ("black beans",),
        ("corn",),
        ("avocado",),
        ("tomato",),
        ("lettuce",),
        ("cucumber",),
        ("feta cheese",),
        ("olives",),
        ("beef",),
        ("salsa",),
        ("lentils",),
        ("carrot",),
        ("onion",),
        ("flour",),
        ("milk",),
        ("egg",),
        ("bread",),
        ("lemon juice",),
        ("salt",),
        ("pepper",)
    ]

    cursor.executemany("""
        INSERT INTO ingredients (name)
        VALUES (?)
    """, ingredients)

    recipe_ingredients = [
        # Spaghetti Marinara
        (1, 1, "200g"),
        (1, 2, "1 cup"),
        (1, 3, "2 cloves"),
        (1, 4, "1 tbsp"),

        # Chicken Stir Fry
        (2, 5, "250g"),
        (2, 6, "1 cup"),
        (2, 7, "2 tbsp"),
        (2, 8, "1 cup"),
        (2, 9, "1 whole"),

        # Veggie Tacos
        (3, 10, "4 tortillas"),
        (3, 11, "1 cup"),
        (3, 12, "1 cup"),
        (3, 13, "1 sliced"),
        (3, 14, "1 diced"),
        (3, 15, "1 cup"),

        # Greek Salad
        (4, 14, "2 diced"),
        (4, 15, "2 cups"),
        (4, 16, "1 sliced"),
        (4, 17, "1/2 cup"),
        (4, 18, "1/4 cup"),
        (4, 4, "1 tbsp"),

        # Beef Burrito Bowl
        (5, 19, "250g"),
        (5, 8, "1 cup"),
        (5, 11, "1 cup"),
        (5, 20, "1/2 cup"),
        (5, 13, "1 sliced"),
        (5, 12, "1/2 cup"),

        # Lentil Soup
        (6, 21, "1 cup"),
        (6, 22, "2 chopped"),
        (6, 23, "1 chopped"),
        (6, 3, "2 cloves"),
        (6, 29, "to taste"),
        (6, 30, "to taste"),

        # Pancakes
        (7, 24, "1 cup"),
        (7, 25, "3/4 cup"),
        (7, 26, "1"),
        (7, 29, "1 pinch"),

        # Avocado Toast
        (8, 27, "2 slices"),
        (8, 13, "1"),
        (8, 28, "1 tsp"),
        (8, 29, "to taste"),
        (8, 30, "to taste")
    ]

    cursor.executemany("""
        INSERT INTO recipe_ingredients (recipe_id, ingredient_id, quantity)
        VALUES (?, ?, ?)
    """, recipe_ingredients)


def main():
    conn = create_connection()
    cursor = conn.cursor()

    drop_tables(cursor)
    create_tables(cursor)
    insert_sample_data(cursor)

    conn.commit()
    conn.close()

    print("Database setup complete. 'recipes.db' has been created with sample data.")


if __name__ == "__main__":
    main()