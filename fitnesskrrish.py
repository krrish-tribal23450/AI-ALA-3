# fitness_nutrition_bot_flask.py

from flask import Flask, render_template_string, request

app = Flask(__name__)

# HTML template for the chatbot interface
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Fitness & Nutrition Coach 💪</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f4f4f4; padding: 20px; }
        .chatbox { max-width: 600px; margin: auto; background: white; padding: 20px; border-radius: 10px; }
        h2 { text-align: center; color: #2c3e50; }
        .response { background: #ecf0f1; padding: 10px; border-radius: 5px; margin-top: 10px; }
        input[type="text"] { width: 100%; padding: 10px; margin-top: 10px; }
        input[type="submit"] { padding: 10px 20px; margin-top: 10px; }
    </style>
</head>
<body>
    <div class="chatbox">
        <h2>💪 FITNESS & NUTRITION COACH 💪</h2>
        <form method="post">
            <label>What would you like help with?</label>
            <input type="text" name="user_input" placeholder="Type your question here..." required>
            <input type="submit" value="Ask">
        </form>
        {% if response %}
            <div class="response"><strong>Coach:</strong> {{ response }}</div>
        {% endif %}
    </div>
</body>
</html>
"""

# Chatbot logic
def get_bot_response(user_input):
    user_input = user_input.lower().strip()

    if user_input == 'quit':
        return "Keep up the great work! Stay healthy! 🏃‍♂️"
    elif 'weight loss' in user_input or 'lose weight' in user_input:
        return "Focus on: Calorie deficit, cardio 3-4x/week, strength training 2-3x/week, and high-protein meals."
    elif 'muscle' in user_input or 'gain weight' in user_input:
        return "Try: Progressive overload, 8-12 reps per set, eat 1.6g protein per kg bodyweight, and get enough sleep."
    elif 'healthy food' in user_input or 'nutrition' in user_input:
        return "Fill your plate with: 50% vegetables, 25% protein, 25% whole grains. Drink plenty of water!"
    elif 'beginner' in user_input or 'start workout' in user_input:
        return "Start with: 30 min walks, bodyweight exercises (squats, push-ups), 3 days/week. Consistency is key!"
    elif 'cardio' in user_input or 'running' in user_input:
        return "Great options: Brisk walking, cycling, swimming, or jump rope. Aim for 150 min moderate cardio weekly."
    elif 'protein' in user_input:
        return "Excellent sources: Chicken, fish, eggs, Greek yogurt, lentils, tofu, and protein shakes."
    elif 'home workout' in user_input or 'no equipment' in user_input:
        return "Try: Squats, push-ups, lunges, planks, and jumping jacks. 3 sets of 12-15 reps each."
    elif 'when to eat' in user_input or 'meal timing' in user_input:
        return "Eat every 3-4 hours. Pre-workout: Carbs + protein 1-2 hours before. Post-workout: Protein within 1 hour."
    elif 'motivation' in user_input or 'lazy' in user_input:
        return "Set small goals, track progress, find a workout buddy, and remember why you started!"
    else:
        return "I can help with workouts, nutrition plans, exercise tips, or motivation. What specifically interests you?"

# Flask route
@app.route("/", methods=["GET", "POST"])
def chatbot():
    response = None
    if request.method == "POST":
        user_input = request.form["user_input"]
        response = get_bot_response(user_input)
    return render_template_string(HTML_TEMPLATE, response=response)

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
