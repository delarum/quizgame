
"""
╔══════════════════════════════════════════╗
║         CLI QUIZ GAME APPLICATION        ║
║   Interactive Terminal Quiz with Timer   ║
╚══════════════════════════════════════════╝
"""

import json
import random
import time
import sys
import os

BUILTIN_QUESTIONS = {
    "general": [
        {
            "question": "What is the capital of France?",
            "choices": {"A": "Berlin", "B": "Madrid", "C": "Paris", "D": "Rome"},
            "answer": "C",
            "difficulty": "easy"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "choices": {"A": "Venus", "B": "Mars", "C": "Jupiter", "D": "Saturn"},
            "answer": "B",
            "difficulty": "easy"
        },
        {
            "question": "Who painted the Mona Lisa?",
            "choices": {"A": "Vincent van Gogh", "B": "Pablo Picasso", "C": "Michelangelo", "D": "Leonardo da Vinci"},
            "answer": "D",
            "difficulty": "easy"
        },
        {
            "question": "What is the largest ocean on Earth?",
            "choices": {"A": "Atlantic Ocean", "B": "Indian Ocean", "C": "Pacific Ocean", "D": "Arctic Ocean"},
            "answer": "C",
            "difficulty": "easy"
        },
        {
            "question": "How many continents are there on Earth?",
            "choices": {"A": "5", "B": "6", "C": "7", "D": "8"},
            "answer": "C",
            "difficulty": "easy"
        },
        {
            "question": "Which country has the largest population in the world?",
            "choices": {"A": "India", "B": "USA", "C": "Russia", "D": "China"},
            "answer": "D",
            "difficulty": "medium"
        },
        {
            "question": "What is the chemical symbol for Gold?",
            "choices": {"A": "Go", "B": "Gd", "C": "Au", "D": "Ag"},
            "answer": "C",
            "difficulty": "medium"
        },
        {
            "question": "In which year did World War II end?",
            "choices": {"A": "1943", "B": "1944", "C": "1945", "D": "1946"},
            "answer": "C",
            "difficulty": "medium"
        },
        {
            "question": "What is the speed of light (approx.) in km/s?",
            "choices": {"A": "150,000", "B": "200,000", "C": "250,000", "D": "300,000"},
            "answer": "D",
            "difficulty": "hard"
        },
        {
            "question": "Which element has the atomic number 79?",
            "choices": {"A": "Silver", "B": "Gold", "C": "Platinum", "D": "Copper"},
            "answer": "B",
            "difficulty": "hard"
        }
    ],
    "math": [
        {
            "question": "What is 15 × 13?",
            "choices": {"A": "185", "B": "195", "C": "175", "D": "205"},
            "answer": "B",
            "difficulty": "easy"
        },
        {
            "question": "What is the square root of 144?",
            "choices": {"A": "10", "B": "11", "C": "12", "D": "13"},
            "answer": "C",
            "difficulty": "easy"
        },
        {
            "question": "What is 2⁸ (2 to the power of 8)?",
            "choices": {"A": "128", "B": "256", "C": "512", "D": "64"},
            "answer": "B",
            "difficulty": "medium"
        },
        {
            "question": "What is the value of π (pi) to 2 decimal places?",
            "choices": {"A": "3.12", "B": "3.14", "C": "3.16", "D": "3.18"},
            "answer": "B",
            "difficulty": "easy"
        },
        {
            "question": "If a triangle has angles 45° and 60°, what is the third angle?",
            "choices": {"A": "65°", "B": "70°", "C": "75°", "D": "80°"},
            "answer": "C",
            "difficulty": "medium"
        },
        {
            "question": "What is the derivative of x² with respect to x?",
            "choices": {"A": "x", "B": "2x", "C": "x²", "D": "2"},
            "answer": "B",
            "difficulty": "medium"
        },
        {
            "question": "How many prime numbers are there between 1 and 20?",
            "choices": {"A": "6", "B": "7", "C": "8", "D": "9"},
            "answer": "C",
            "difficulty": "hard"
        },
        {
            "question": "What is the sum of interior angles of a hexagon?",
            "choices": {"A": "540°", "B": "620°", "C": "720°", "D": "900°"},
            "answer": "C",
            "difficulty": "hard"
        }
    ],
    "history": [
        {
            "question": "In which year did Christopher Columbus first arrive in the Americas?",
            "choices": {"A": "1488", "B": "1490", "C": "1492", "D": "1494"},
            "answer": "C",
            "difficulty": "easy"
        },
        {
            "question": "Who was the first President of the United States?",
            "choices": {"A": "John Adams", "B": "Thomas Jefferson", "C": "George Washington", "D": "Benjamin Franklin"},
            "answer": "C",
            "difficulty": "easy"
        },
        {
            "question": "The French Revolution began in which year?",
            "choices": {"A": "1776", "B": "1783", "C": "1789", "D": "1799"},
            "answer": "C",
            "difficulty": "medium"
        },
        {
            "question": "Which ancient wonder was located in Alexandria, Egypt?",
            "choices": {"A": "The Colossus of Rhodes", "B": "The Lighthouse of Alexandria", "C": "The Hanging Gardens", "D": "The Statue of Zeus"},
            "answer": "B",
            "difficulty": "medium"
        },
        {
            "question": "Who was the first woman to win a Nobel Prize?",
            "choices": {"A": "Rosalind Franklin", "B": "Ada Lovelace", "C": "Marie Curie", "D": "Florence Nightingale"},
            "answer": "C",
            "difficulty": "medium"
        },
        {
            "question": "The Berlin Wall fell in which year?",
            "choices": {"A": "1987", "B": "1988", "C": "1989", "D": "1990"},
            "answer": "C",
            "difficulty": "medium"
        },
        {
            "question": "Which empire was ruled by Genghis Khan?",
            "choices": {"A": "Ottoman Empire", "B": "Mongol Empire", "C": "Roman Empire", "D": "Persian Empire"},
            "answer": "B",
            "difficulty": "easy"
        },
        {
            "question": "In which year did the Titanic sink?",
            "choices": {"A": "1910", "B": "1912", "C": "1914", "D": "1916"},
            "answer": "B",
            "difficulty": "easy"
        }
    ],
    "science": [
        {
            "question": "What is the powerhouse of the cell?",
            "choices": {"A": "Nucleus", "B": "Ribosome", "C": "Mitochondria", "D": "Vacuole"},
            "answer": "C",
            "difficulty": "easy"
        },
        {
            "question": "What gas do plants absorb during photosynthesis?",
            "choices": {"A": "Oxygen", "B": "Nitrogen", "C": "Carbon Dioxide", "D": "Hydrogen"},
            "answer": "C",
            "difficulty": "easy"
        },
        {
            "question": "What is the most abundant gas in Earth's atmosphere?",
            "choices": {"A": "Oxygen", "B": "Carbon Dioxide", "C": "Argon", "D": "Nitrogen"},
            "answer": "D",
            "difficulty": "medium"
        },
        {
            "question": "How many bones are in the adult human body?",
            "choices": {"A": "186", "B": "196", "C": "206", "D": "216"},
            "answer": "C",
            "difficulty": "medium"
        },
        {
            "question": "What is the hardest natural substance on Earth?",
            "choices": {"A": "Steel", "B": "Titanium", "C": "Quartz", "D": "Diamond"},
            "answer": "D",
            "difficulty": "easy"
        },
        {
            "question": "Which planet has the most moons in our solar system?",
            "choices": {"A": "Jupiter", "B": "Saturn", "C": "Uranus", "D": "Neptune"},
            "answer": "B",
            "difficulty": "hard"
        },
        {
            "question": "What is the unit of electrical resistance?",
            "choices": {"A": "Volt", "B": "Ampere", "C": "Watt", "D": "Ohm"},
            "answer": "D",
            "difficulty": "medium"
        },
        {
            "question": "DNA stands for?",
            "choices": {"A": "Deoxyribonucleic Acid", "B": "Diribonucleic Acid", "C": "Dinucleic Riboacid", "D": "Deoxyribose Nucleic Acid"},
            "answer": "A",
            "difficulty": "medium"
        }
    ]
}



COLORS = {
    "reset":  "\033[0m",
    "bold":   "\033[1m",
    "green":  "\033[92m",
    "red":    "\033[91m",
    "yellow": "\033[93m",
    "cyan":   "\033[96m",
    "blue":   "\033[94m",
    "magenta":"\033[95m",
    "white":  "\033[97m",
    "dim":    "\033[2m",
}

def c(color, text):
    """Wrap text in ANSI color codes."""
    return f"{COLORS.get(color, '')}{text}{COLORS['reset']}"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def print_banner():
    clear()
    banner = r"""
  ╔═══════════════════════════════════════════════════╗
  ║                                                   ║
  ║    ██████╗ ██╗   ██╗██╗███████╗                  ║
  ║   ██╔═══██╗██║   ██║██║╚══███╔╝                  ║
  ║   ██║   ██║██║   ██║██║  ███╔╝                   ║
  ║   ██║▄▄ ██║██║   ██║██║ ███╔╝                    ║
  ║   ╚██████╔╝╚██████╔╝██║██████╗                   ║
  ║    ╚══▀▀═╝  ╚═════╝ ╚═╝╚══════╝                  ║
  ║                                                   ║
  ║         C L I   Q U I Z   G A M E                ║
  ║                                                   ║
  ╚═══════════════════════════════════════════════════╝
    """
    print(c("cyan", banner))

def print_separator(char="─", width=54):
    print(c("dim", char * width))

def countdown_bar(seconds, label="Time remaining"):
    """Display an animated countdown timer."""
    for remaining in range(seconds, 0, -1):
        blocks = int((remaining / seconds) * 20)
        bar = "█" * blocks + "░" * (20 - blocks)
        color = "green" if remaining > seconds * 0.5 else ("yellow" if remaining > seconds * 0.25 else "red")
        sys.stdout.write(f"\r  {c(color, f'⏱  {label}: [{bar}] {remaining:2d}s')}  ")
        sys.stdout.flush()
        time.sleep(1)
    sys.stdout.write("\r" + " " * 60 + "\r")
    sys.stdout.flush()



#  QUESTION LOADER


def load_questions_from_json(filepath):
    """Load questions from an external JSON file."""
    try:
        with open(filepath, "r") as f:
            data = json.load(f)
        print(c("green", f"  ✓ Loaded questions from {filepath}"))
        return data
    except FileNotFoundError:
        print(c("yellow", f"  ⚠  File '{filepath}' not found. Using built-in questions."))
        return None
    except json.JSONDecodeError as e:
        print(c("red", f"  ✗ JSON parse error: {e}. Using built-in questions."))
        return None


#  GAME LOGIC


def get_feedback(score, total):
    """Return feedback string based on score percentage."""
    pct = (score / total) * 100 if total > 0 else 0
    if pct == 100:
        return c("cyan",   "Wow!!!  PERFECT SCORE! Outstanding!")
    elif pct >= 80:
        return c("green",  "  Excellent! You really know your stuff!")
    elif pct >= 60:
        return c("yellow", "  Good job! Keep it up!")
    elif pct >= 40:
        return c("yellow", "  Not bad, Maybe you could do better.")
    else:
        return c("red",    "  Try Again! I think you should atleast pick up a book or watch the news or something.")

def select_category(question_bank):
    """Let the user pick a quiz category."""
    categories = list(question_bank.keys())
    print(c("bold", "\n  Choose a category:\n"))
    for i, cat in enumerate(categories, 1):
        count = len(question_bank[cat])
        print(f"    {c('cyan', str(i))}. {c('white', cat.title())}  {c('dim', f'({count} questions)')}")
    print(f"    {c('cyan', str(len(categories)+1))}. {c('white', 'All Categories')}  {c('dim', '(mixed)')}")
    print()

    while True:
        try:
            choice = input(c("yellow", "  Enter number: ")).strip()
            idx = int(choice)
            if 1 <= idx <= len(categories):
                selected_cat = categories[idx - 1]
                print(c("green", f"\n  ✓ Category: {selected_cat.title()}"))
                return selected_cat, question_bank[selected_cat]
            elif idx == len(categories) + 1:
                all_q = [q for qs in question_bank.values() for q in qs]
                print(c("green", "\n  ✓ Category: All Categories"))
                return "All Categories", all_q
            else:
                print(c("red", f"  ✗ Please enter a number between 1 and {len(categories)+1}"))
        except ValueError:
            print(c("red", "  ✗ Invalid input. Please enter a number."))

def select_question_count(total_available):
    """Ask how many questions the user wants."""
    print(c("bold", f"\n  How many questions? (1–{total_available})\n"))
    while True:
        try:
            val = input(c("yellow", f"  Enter number [default: {min(10, total_available)}]: ")).strip()
            if val == "":
                return min(10, total_available)
            n = int(val)
            if 1 <= n <= total_available:
                return n
            else:
                print(c("red", f"  ✗ Please enter a number between 1 and {total_available}."))
        except ValueError:
            print(c("red", "  ✗ Invalid input. Please enter a number."))

def select_timer():
    """Ask if user wants a per-question timer."""
    print(c("bold", "\n  Enable question timer?\n"))
    print(f"    {c('cyan','1')}. Yes — 15 seconds per question")
    print(f"    {c('cyan','2')}. Yes — 30 seconds per question")
    print(f"    {c('cyan','3')}. No timer\n")
    while True:
        try:
            choice = input(c("yellow", "  Enter number [default: 3]: ")).strip()
            if choice == "" or choice == "3":
                return 0
            elif choice == "1":
                return 15
            elif choice == "2":
                return 30
            else:
                print(c("red", "  ✗ Enter 1, 2, or 3."))
        except ValueError:
            print(c("red", "  ✗ Invalid input."))

def get_player_name():
    """Get the player's name."""
    name = input(c("yellow", "\n  Enter your name: ")).strip()
    return name if name else "Player"

def ask_question(q_num, total, question_data, timer_seconds, score):
    """Display a question and collect the user's answer. Returns True if correct."""
    print_separator()
    diff_colors = {"easy": "green", "medium": "yellow", "hard": "red"}
    diff = question_data.get("difficulty", "medium")
    diff_label = c(diff_colors.get(diff, "white"), f"[{diff.upper()}]")

    print(f"\n  {c('dim', f'Question {q_num}/{total}')}  {diff_label}  {c('dim', f'Score: {score}/{q_num-1}')}\n")
    print(f"  {c('white', c('bold', question_data['question']))}\n")

    for key in ["A", "B", "C", "D"]:
        print(f"    {c('cyan', key)}.  {question_data['choices'][key]}")
    print()

    # Start timer in background (blocking countdown)
    if timer_seconds > 0:
        import threading
        timed_out = [False]

        def run_countdown():
            countdown_bar(timer_seconds)
            timed_out[0] = True

        timer_thread = threading.Thread(target=run_countdown, daemon=True)
        timer_thread.start()

        start = time.time()
        answer = None
        while not timed_out[0]:
            try:
                # Non-blocking input is tricky on all platforms; use simple input()
                # Timer thread will finish but input() blocks — we handle gracefully
                raw = input(c("yellow", "  Your answer (A/B/C/D): ")).strip().upper()
                if not timed_out[0]:
                    answer = raw
                break
            except EOFError:
                break

        if timed_out[0] or answer is None:
            print(c("red", "\n   Time's up!"))
            answer = ""
        else:
            elapsed = time.time() - start
            # Let timer thread finish cleanly
            timer_thread.join(timeout=0.1)
    else:
        # No timer — simple input with try/except
        while True:
            try:
                answer = input(c("yellow", "  Your answer (A/B/C/D): ")).strip().upper()
                if answer in ["A", "B", "C", "D"]:
                    break
                else:
                    print(c("red", "  ✗ Invalid input. Please enter A, B, C, or D."))
            except (ValueError, KeyboardInterrupt):
                print(c("red", "  ✗ Invalid input. Please enter A, B, C, or D."))

    correct = question_data["answer"]
    is_correct = answer == correct

    if is_correct:
        print(c("green", "\n  ✓  Correct! Well done!\n"))
    elif answer == "":
        print(c("red", f"\n  ✗  No answer. Correct answer was {c('bold', correct)}: {question_data['choices'][correct]}\n"))
    else:
        print(c("red", f"\n  ✗  Wrong! Correct answer was {c('bold', correct)}: {question_data['choices'][correct]}\n"))

    time.sleep(1.2)
    return is_correct

def show_results(player_name, score, total, category, time_taken, wrong_questions):
    """Display final results screen."""
    clear()
    print_banner()
    pct = int((score / total) * 100) if total > 0 else 0
    bar_filled = int(pct / 5)
    bar = "█" * bar_filled + "░" * (20 - bar_filled)

    bar_color = "green" if pct >= 80 else ("yellow" if pct >= 50 else "red")

    print(c("bold", f"\n  🎉  QUIZ COMPLETE, {player_name.upper()}!\n"))
    print_separator()
    print(f"\n  Category:     {c('cyan', category)}")
    print(f"  Score:        {c('white', c('bold', f'{score} / {total}'))}  ({pct}%)")
    print(f"  Progress:     {c(bar_color, f'[{bar}]')}")
    print(f"  Time taken:   {c('dim', f'{int(time_taken)}s')}")
    print(f"\n  {get_feedback(score, total)}\n")

    if wrong_questions:
        print_separator()
        print(c("bold", "\n    Review — Questions you missed:\n"))
        for i, q in enumerate(wrong_questions, 1):
            correct_key = q["answer"]
            correct_text = q["choices"][correct_key]
            print(f"  {c('dim', str(i)+'.')} {q['question']}")
            print(f"      {c('green', f'✓ {correct_key}. {correct_text}')}\n")

    print_separator()

def play_again():
    """Ask if the player wants to play again."""
    print()
    ans = input(c("yellow", "  Play again? (y/n): ")).strip().lower()
    return ans in ["y", "yes"]



#  MAIN GAME LOOP


def main():
    print_banner()

    # Try loading external questions
    question_bank = None
    if len(sys.argv) > 1:
        question_bank = load_questions_from_json(sys.argv[1])
    if question_bank is None:
        question_bank = BUILTIN_QUESTIONS

    player_name = get_player_name()

    while True:
        print_banner()
        print(c("cyan", f"\n  Welcome, {c('bold', player_name)}! Let's test your knowledge.\n"))

        category_name, questions = select_category(question_bank)
        num_questions = select_question_count(len(questions))
        timer_seconds = select_timer()

        # Shuffle and slice
        random.shuffle(questions)
        selected = questions[:num_questions]

        score = 0
        wrong_questions = []
        start_time = time.time()

        clear()
        print_banner()
        print(c("bold", f"\n    Starting quiz: {c('cyan', category_name)}"))
        print(c("dim", f"     {num_questions} questions" + (f" | {timer_seconds}s per question" if timer_seconds else " | No timer")))
        time.sleep(1.5)

        for i, question in enumerate(selected, 1):
            clear()
            print_banner()
            correct = ask_question(i, num_questions, question, timer_seconds, score)
            if correct:
                score += 1
            else:
                wrong_questions.append(question)

        elapsed = time.time() - start_time
        show_results(player_name, score, num_questions, category_name, elapsed, wrong_questions)

        if not play_again():
            print(c("cyan", f"\n  Thanks for playing, {player_name}! See you next time. \n"))
            break

    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(c("yellow", "\n\n  Quiz interrupted. Goodbye!\n"))
        sys.exit(0)