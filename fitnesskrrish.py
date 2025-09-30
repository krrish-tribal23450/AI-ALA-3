# Fitness & Nutrition Coach Chatbot
# Created by: [Your Name] and [Partner's Name]
# Group Project - Basic Chatbot Creation

def fitness_nutrition_bot():
    print("=" * 50)
    print("    💪 FITNESS & NUTRITION COACH 💪")
    print("=" * 50)
    print("I can help with workouts, nutrition, and health tips!")
    print("Type 'quit' to end the session")
    print("-" * 50)
    
    while True:
        user_input = input("\nWhat would you like help with? ").lower().strip()
        
        # Exit condition
        if user_input == 'quit':
            print("Keep up the great work! Stay healthy! 🏃‍♂️")
            break
            
        # 1. Weight loss
        elif 'weight loss' in user_input or 'lose weight' in user_input:
            print("Focus on: Calorie deficit, cardio 3-4x/week, strength training 2-3x/week, and high-protein meals.")
            
        # 2. Muscle building
        elif 'muscle' in user_input or 'gain weight' in user_input:
            print("Try: Progressive overload, 8-12 reps per set, eat 1.6g protein per kg bodyweight, and get enough sleep.")
            
        # 3. Healthy eating
        elif 'healthy food' in user_input or 'nutrition' in user_input:
            print("Fill your plate with: 50% vegetables, 25% protein, 25% whole grains. Drink plenty of water!")
            
        # 4. Beginner workout
        elif 'beginner' in user_input or 'start workout' in user_input:
            print("Start with: 30 min walks, bodyweight exercises (squats, push-ups), 3 days/week. Consistency is key!")
            
        # 5. Cardio exercises
        elif 'cardio' in user_input or 'running' in user_input:
            print("Great options: Brisk walking, cycling, swimming, or jump rope. Aim for 150 min moderate cardio weekly.")
            
        # 6. Protein sources
        elif 'protein' in user_input:
            print("Excellent sources: Chicken, fish, eggs, Greek yogurt, lentils, tofu, and protein shakes.")
            
        # 7. Home workouts
        elif 'home workout' in user_input or 'no equipment' in user_input:
            print("Try: Squats, push-ups, lunges, planks, and jumping jacks. 3 sets of 12-15 reps each.")
            
        # 8. Meal timing
        elif 'when to eat' in user_input or 'meal timing' in user_input:
            print("Eat every 3-4 hours. Pre-workout: Carbs + protein 1-2 hours before. Post-workout: Protein within 1 hour.")
            
        # 9. Motivation
        elif 'motivation' in user_input or 'lazy' in user_input:
            print("Set small goals, track progress, find a workout buddy, and remember why you started!")
            
        # 10. Default response
        else:
            print("I can help with workouts, nutrition plans, exercise tips, or motivation. What specifically interests you?")

# Start the chatbot
if __name__ == "__main__":
    fitness_nutrition_bot()