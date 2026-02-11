import random
import time
import math

def run_quiz():
    score = 0
    total_time = 0
    questions_count = 5

    print("--- Welcome to the Math Master Quiz ---")
    
    for i in range(questions_count):
        # Generate two random numbers
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)
        
        # Start the timer
        start_tick = time.time()
        
        # Logic: Create a question (Example: num1 * num2)
        correct_answer = num1 * num2
        user_answer = int(input(f"Question {i+1}: What is {num1} * {num2}? "))
        
        # End the timer
        end_tick = time.time()
        duration = end_tick - start_tick
        total_time += duration
        
        # Check answer and award bonus if duration < 5 seconds
        if user_answer == correct_answer:
            score += 1
            if duration < 5:
                print("Fast Answer! Bonus point added.")
                score += 1
        else:
            print(f"Wrong! The answer was {correct_answer}")

    # Final Results
    print("--- Quiz Results ---")
    print(f"Final Score: {score}")
    print(f"Average Speed: {round(total_time / questions_count, 2)} seconds")

if __name__ == "__main__":
    run_quiz()