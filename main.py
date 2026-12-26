QUESTIONS = [
    ["Who is Shah Rukh Khan?", "WWE Wrestler", "Plumber", "Actor", "Astronaut", 3],
    ["What is the capital of France?", "Berlin", "Paris", "Rome", "London", 2],
    ["Which planet is known as the Red Planet?", "Earth", "Venus", "Mars", "Jupiter", 3],
    ["What is the largest mammal?", "Shark", "Blue Whale", "Elephant", "Giraffe", 2],
    ["Who wrote 'Romeo and Juliet'?", "William Shakespeare", "Jane Austen", "Charles Dickens", "Homer", 1],
    ["What is the square root of 64?", "8", "10", "6", "12", 1],
    ["Which country is known as the Land of the Rising Sun?", "India", "South Korea", "Japan", "China", 3],
    ["Who painted the Mona Lisa?", "Claude Monet", "Pablo Picasso", "Leonardo da Vinci", "Vincent Van Gogh", 3],
    ["What is the fastest land animal?", "Horse", "Lion", "Cheetah", "Elephant", 3],
    ["Which ocean is the largest?", "Indian Ocean", "Pacific Ocean", "Atlantic Ocean", "Arctic Ocean", 2],
    ["What is the capital of Ghana?", "Nairobi", "Lome", "Accra", "Kumasi", 3],
]

PRIZES = [100000, 320000, 40000, 450000, 500000, 1000000, 2000000, 3000000, 4000000, 5000000, 6000000]


def display_question(question_data: list) -> None:
    """Prints the question text and its four multiple-choice options."""
    print(f"\n{question_data[0]}")
    labels = ["a", "b", "c", "d"]
    for label, option in zip(labels, question_data[1:5]):
        print(f"{label}. {option}")


def get_user_answer() -> int:
    """Prompts the user for a valid choice between 1 and 4."""
    while True:
        try:
            choice = int(input("Enter your answer (1 for a, 2 for b, 3 for c, 4 for d): "))
            if 1 <= choice <= 4:
                return choice
            print("Invalid choice. Please enter a number between 1 and 4.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def check_answer(user_choice: int, correct_answer: int) -> bool:
    """Evaluates the user's answer and prints feedback."""
    if user_choice == correct_answer:
        print("Correct Answer!")
        return True
    
    print(f"Incorrect, the correct answer was {correct_answer}.")
    print("Better luck next time!")
    return False


def play_quiz(questions: list, prizes: list) -> None:
    """Main game loop coordinating the quiz."""
    for i, question in enumerate(questions):
        display_question(question)
        user_choice = get_user_answer()
        
        if not check_answer(user_choice, question[5]):
            break
            
        print(f"You won {prizes[i]}!")
    else:
        print("\nCongratulations! You answered all questions correctly!")


if __name__ == "__main__":
    play_quiz(QUESTIONS, PRIZES)
