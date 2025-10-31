from flask import Flask, render_template, request

app = Flask(__name__)

# --- Bot logic ---
def get_bot_response(user_input):
    user_input = user_input.lower().strip()

    responses = {
        "weight loss": "Focus on: Calorie deficit, cardio 3-4x/week, strength training 2-3x/week, and high-protein meals.",
        "lose weight": "Focus on: Calorie deficit, cardio, strength training, high-protein meals.",
        "muscle": "Try: Progressive overload, 8-12 reps, 1.6g protein/kg, proper sleep.",
        "gain weight": "Increase calories with nutrient-dense foods. Strength train regularly.",
        "nutrition": "Balanced plate: 50% veggies, 25% protein, 25% whole grains.",
        "healthy food": "Choose whole foods: veggies, lean protein, healthy fats, whole grains.",
        "beginner": "Start simple: 30-min walks, squats, push-ups 3x/week. Focus on consistency.",
        "start workout": "Begin with bodyweight exercises and gradually add intensity.",
        "cardio": "Try walking, cycling, swimming, or HIIT. Aim for 150 min/week.",
        "running": "Start slow, use proper shoes, gradually build distance.",
        "protein": "Top sources: Chicken, fish, eggs, Greek yogurt, legumes, tofu.",
        "home workout": "Bodyweight moves: Squats, lunges, push-ups, planks, jumping jacks.",
        "no equipment": "Use: Push-ups, squats, lunges, wall sits, planks.",
        "meal timing": "Eat every 3-4 hrs. Pre: carbs + protein. Post: protein-rich meal.",
        "when to eat": "Time meals around workouts for energy and recovery.",
        "motivation": "Set small goals, track progress, stay consistent.",
        "lazy": "Start with 5-10 min daily movement. Build habits slowly.",
        "hydration": "Aim for 2-3 liters/day. More if active.",
        "calories": "Understand your TDEE. Use apps to track food intake.",
        "vegetarian": "Include lentils, beans, tofu, quinoa, nuts for protein.",
        "fat loss": "Prioritize strength training + calorie deficit. Avoid fad diets.",
        "supplements": "Use if needed: Whey, creatine, multivitamins. Food first.",
        "stretching": "Dynamic warm-up before, static stretches after workouts.",
        "recovery": "Rest 1-2 days/week. Sleep 7-9 hours. Stay hydrated.",
        "sleep": "Vital for muscle recovery, hormone balance. Aim for 7-9 hrs.",
        "creatine": "Helps with strength and endurance. 3-5g/day recommended.",
        "cheat meals": "1-2 per week is fine. Balance and moderation are key."
    }

    for keyword, reply in responses.items():
        if keyword in user_input:
            return reply

    if user_input == "quit":
        return "Keep up the great work! Stay healthy! 🏃‍♂️"

    return "I can help with workouts, nutrition plans, exercise tips, or motivation. What specifically interests you?"

# --- Flask Routes ---
@app.route("/", methods=["GET", "POST"])
def chatbot():
    response = None
    user_input = None
    if request.method == "POST":
        user_input = request.form["user_input"]
        response = get_bot_response(user_input)
    return render_template("index.html", response=response, user_input=user_input)


if __name__ == "__main__":
    app.run(debug=True)
