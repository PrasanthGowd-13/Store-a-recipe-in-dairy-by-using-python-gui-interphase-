import tkinter as tk
from tkinter import messagebox, simpledialog, scrolledtext
import json, re, os

# ---------------------------
# Gastronomic Knowledge Base
# ---------------------------

DATA_FILE = "recipes.json"

# Load or create recipe database
if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        recipes = json.load(f)
else:
    recipes = []

# ---------- Functions ----------

def save_data():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(recipes, f, indent=4, ensure_ascii=False)

def add_recipe():
    name = simpledialog.askstring("Add Recipe", "Recipe name:")
    if not name: return
    ingredients = simpledialog.askstring("Ingredients", "List ingredients (comma-separated):")
    if not ingredients: return
    steps = simpledialog.askstring("Preparation Steps", "Describe the preparation:")
    if not steps: return

    recipes.append({
        "name": name.strip(),
        "ingredients": [i.strip().lower() for i in ingredients.split(",")],
        "steps": steps.strip()
    })
    save_data()
    messagebox.showinfo("Success", f"Recipe '{name}' added successfully!")

def search_recipes():
    query = simpledialog.askstring("Search", "Enter ingredients (comma-separated):")
    if not query: return
    query_ingredients = [q.strip().lower() for q in query.split(",")]

    pattern = re.compile("|".join(map(re.escape, query_ingredients)), re.IGNORECASE)
    matches = []
    for recipe in recipes:
        ing_str = ", ".join(recipe["ingredients"])
        if all(re.search(re.escape(q), ing_str, re.IGNORECASE) for q in query_ingredients):
            matches.append(recipe)

    output_box.delete(1.0, tk.END)
    if matches:
        for r in matches:
            output_box.insert(tk.END, f"🍽️ {r['name']}\n")
            output_box.insert(tk.END, f"Ingredients: {', '.join(r['ingredients'])}\n")
            output_box.insert(tk.END, f"Steps: {r['steps']}\n{'-'*50}\n")
    else:
        output_box.insert(tk.END, "No recipes found for those ingredients.\n")

def view_all():
    output_box.delete(1.0, tk.END)
    if not recipes:
        output_box.insert(tk.END, "No recipes stored yet.\n")
        return
    for r in recipes:
        output_box.insert(tk.END, f"🍽️ {r['name']}\n")
        output_box.insert(tk.END, f"Ingredients: {', '.join(r['ingredients'])}\n")
        output_box.insert(tk.END, f"Steps: {r['steps']}\n{'-'*50}\n")

# ---------- GUI ----------

root = tk.Tk()
root.title("🍳 Gastronomic Knowledge Base")
root.geometry("700x500")

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Button(frame, text="➕ Add Recipe", command=add_recipe, width=15).grid(row=0, column=0, padx=5)
tk.Button(frame, text="🔍 Search Recipes", command=search_recipes, width=15).grid(row=0, column=1, padx=5)
tk.Button(frame, text="📜 View All", command=view_all, width=15).grid(row=0, column=2, padx=5)
tk.Button(frame, text="❌ Exit", command=root.quit, width=15).grid(row=0, column=3, padx=5)

output_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=80, height=25)
output_box.pack(pady=10)

root.mainloop()