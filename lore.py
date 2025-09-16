from flask import Flask, render_template_string, request, redirect, url_for
import os

app = Flask(__name__)

# Change this password to something secret only you know
ADMIN_PASSWORD = "supersecret123"

# File to store lore
LORE_FILE = "lore.txt"

# Load lore from file
def load_lore():
    if os.path.exists(LORE_FILE):
        with open(LORE_FILE, "r", encoding="utf-8") as f:
            return [line.strip() for line in f.read().split("\n---\n") if line.strip()]
    return [
        """The Vordecs is an infinite entity that stores every universe, continuum and reality in it through a pathway of portals. 
        The Vordecs has been around for infinity — but the rules of infinity make things a bit more chaotic... 
        in infinity, since it could be ANYTHING as it’s everything — it warps. 
        Example of this: since no one can observe the Vordecs without exploding from too much knowledge, everyone views the Vordecs in a different way!"""
    ]

# Save lore to file
def save_lore(lore_sections):
    with open(LORE_FILE, "w", encoding="utf-8") as f:
        f.write("\n---\n".join(lore_sections))

# Load existing lore at startup
lore_sections = load_lore()

# HTML template
html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>The Vordecs Lore Archive</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(120deg, #ff9a9e, #fad0c4);
            padding: 20px;
        }
        h1 {
            text-align: center;
            color: #222;
        }
        .lore-box {
            background: #6a5acd;
            color: #fff;
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 6px 12px rgba(0,0,0,0.3);
            margin: 20px auto;
            max-width: 900px;
            font-size: 18px;
            line-height: 1.6;
        }
        form {
            margin: 40px auto;
            max-width: 600px;
            padding: 20px;
            background: #ffffffaa;
            border-radius: 15px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.2);
        }
        form input, form textarea {
            width: 100%;
            margin: 10px 0;
            padding: 10px;
            font-size: 16px;
        }
        form button {
            background: #6a5acd;
            color: #fff;
            border: none;
            padding: 10px 15px;
            font-size: 16px;
            border-radius: 8px;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <h1>🌌 The Vordecs Lore Archive 🌌</h1>
    
    {% for lore in lore_sections %}
    <div class="lore-box">{{ lore }}</div>
    {% endfor %}

    <form method="POST" action="/add">
        <h2>Add New Lore (Admin Only)</h2>
        <textarea name="new_lore" rows="5" placeholder="Enter new lore..."></textarea>
        <input type="password" name="password" placeholder="Enter admin password">
        <button type="submit">Add Lore</button>
    </form>
</body>
</html>
"""

@app.route("/", methods=["GET"])
def home():
    return render_template_string(html_template, lore_sections=lore_sections)

@app.route("/add", methods=["POST"])
def add_lore():
    password = request.form.get("password")
    new_lore = request.form.get("new_lore")

    if password == ADMIN_PASSWORD and new_lore.strip():
        lore_sections.append(new_lore.strip())
        save_lore(lore_sections)
    
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
