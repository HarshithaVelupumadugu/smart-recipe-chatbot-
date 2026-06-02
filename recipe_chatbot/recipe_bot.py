from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "change-this-secret"

recipes = {
    "chicken fried rice": {
        "calories": 450,
        "preparation": "Cook rice separately and allow it to cool. Heat oil in a large pan and sauté chopped onions until soft. Add chicken pieces and cook thoroughly. Add seasonings and mix with rice. Cook for five minutes and serve hot."
    },
    "chicken biryani": {
        "calories": 550,
        "preparation": "Marinate chicken with yogurt and spices. Cook onions until golden brown. Add tomatoes and chicken. Layer with partially cooked basmati rice. Add mint leaves and cook on low flame for twenty minutes. Serve hot."
    },
    "tomato rice": {
        "calories": 250,
        "preparation": "Cook rice and let it cool. Sauté onions with mustard seeds, curry leaves, and tomatoes. Add spices, stir in rice, and simmer briefly. Garnish with coriander and serve hot."
    },
    "masala dosa": {
        "calories": 350,
        "preparation": "Make a thin dosa on a hot pan. Prepare potato masala with onions, green chilies, and spices. Place masala inside the dosa, fold it, and serve with coconut chutney and sambar."
    },
    "veg biryani": {
        "calories": 420,
        "preparation": "Sauté mixed vegetables with biryani spices. Layer partially cooked basmati rice over the vegetables and cook on low flame until fragrant. Serve with raita."
    }
}
# Additional recipes
recipes.update({
    "pizza": {
        "calories": 700,
        "preparation": """
Pizza is a popular Italian dish. Begin by preparing pizza dough using flour, yeast, sugar, salt, and warm water. Allow the dough to rise for one hour. Roll the dough into a circular shape and place it on a baking tray. Spread pizza sauce evenly over the surface. Add mozzarella cheese, onions, capsicum, tomatoes, olives, and other toppings of your choice. Sprinkle oregano and chilli flakes. Bake in a preheated oven at 220°C for 15–20 minutes until the crust becomes golden brown and the cheese melts completely. Remove from the oven, slice into pieces, and serve hot.
"""
    },
    "burger": {
        "calories": 550,
        "preparation": """
A burger is a delicious fast-food item. Start by preparing a vegetable or chicken patty. Grill or fry the patty until fully cooked. Slice a burger bun into two halves and lightly toast it. Spread mayonnaise, ketchup, or burger sauce on both halves. Add lettuce, tomato slices, onion rings, cheese, and the cooked patty. Cover with the top bun and serve with french fries and a cold drink.
"""
    },
    "noodles": {
        "calories": 400,
        "preparation": """
Boil noodles according to package instructions and drain the water. Heat oil in a wok and sauté garlic, onions, carrots, cabbage, and capsicum. Add soy sauce, chilli sauce, pepper powder, and salt. Add the boiled noodles and mix thoroughly. Stir-fry on high flame for a few minutes and serve hot.
"""
    }
})

@app.route("/", methods=["GET", "POST"])
def home():
    history = session.get("history", [])

    if request.method == "POST":
        recipe_name = request.form.get("recipe_name", "").strip()

        if recipe_name:
            history.append({"type": "user", "message": recipe_name})
            key = recipe_name.lower()

            if key in recipes:
                recipe = recipes[key]
                history.append({
                    "type": "bot",
                    "message": f"Recipe: {recipe_name.title()}\nCalories: {recipe['calories']} kcal\n\nPreparation:\n{recipe['preparation']}"
                })
            else:
                history.append({
                    "type": "bot",
                    "message": "🍽 Enter Recipe Name"
                })

        session["history"] = history
        return redirect(url_for("home"))

    return render_template("index.html", history=history)

@app.route("/clear")
def clear():
    session.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)

