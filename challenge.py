import random
import time
import math

def start_challenge():
    print("Welcome to the Professional Math Challenge")
    print("Available levels: 1 (Easy), 2 (Hard)")
    
    level = input("Select your level: ")
    
    score = 0
    total_questions = 5
    start_total_time = time.time()

    for i in range(total_questions):
        print(f"\nQuestion {i + 1} of {total_questions}")
        
        if level == "1":
            # Easy: Addition and Subtraction
            num1 = random.randint(1, 50)
            num2 = random.randint(1, 50)
            operation = random.choice(['+', '-'])
            question_text = f"{num1} {operation} {num2}"
            correct_answer = num1 + num2 if operation == '+' else num1 - num2
        else:
            # Hard: Multiplication and Square Roots
            mode = random.choice(['mul', 'sqrt'])
            if mode == 'mul':
                num1 = random.randint(1, 15)
                num2 = random.randint(1, 15)
                question_text = f"{num1} * {num2}"
                correct_answer = num1 * num2
            else:
                # Square root of a perfect square
                base = random.randint(1, 20)
                square = int(math.pow(base, 2))
                question_text = f"square root of {square}"
                correct_answer = int(math.sqrt(square))

        # Time the specific question
        q_start = time.time()
        
        try:
            user_input = input(f"What is {question_text}? ")
            user_answer = int(user_input)
            q_end = time.time()
            duration = q_end - q_start

            if user_answer == correct_answer:
                if duration < 3:
                    print("Excellent! Lightning fast (Bonus +2 points)")
                    score += 2
                else:
                    print("Correct! (+1 point)")
                    score += 1
            else:
                print(f"Wrong. The correct answer was {correct_answer}")
        
        except ValueError:
            print("Invalid input. You must enter a number!")

    end_total_time = time.time()
    final_duration = round(end_total_time - start_total_time, 2)

    print("\n--- Final Statistics ---")
    print(f"Total Points: {score}")
    print(f"Total Time Taken: {final_duration} seconds")
    print("------------------------")

if __name__ == "__main__":
    start_challenge()