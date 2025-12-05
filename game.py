import random as rnd
import os
import json

# --- Configuration & Data ---
SAVE_FILE = "game_save.json"
HISTORY_FILE = "game_history.txt"

EASY_WORDS = ["apple", "bread", "chair", "dance", "eagle"]
MEDIUM_WORDS = ["banana", "castle", "diamond", "elephant", "freedom"]
HARD_WORDS = ["avocado", "butterfly", "chocolate", "dinosaur", "electric"]

def clear_screen():
    """Clears the terminal screen for a cleaner look."""
    try:
        os.system('cls' if os.name == 'nt' else 'clear')
    except Exception:
        # If clear screen fails (e.g. in some IDEs), just pass
        pass

def load_save():
    """Loads the game state safely."""
    if not os.path.exists(SAVE_FILE):
        return None
    
    try:
        with open(SAVE_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("\n[Error] Save file is corrupted. Starting fresh.")
        return None
    except PermissionError:
        print("\n[Error] Permission denied when reading save file.")
        return None
    except Exception as e:
        print(f"\n[Error] Unexpected error loading save: {e}")
        return None

def save_game(state):
    """Saves the current game state safely."""
    try:
        with open(SAVE_FILE, "w") as f:
            json.dump(state, f)
    except PermissionError:
        print("\n[Warning] Could not save game: Permission denied.")
    except TypeError as e:
        print(f"\n[Error] Data format error while saving: {e}")
    except Exception as e:
        print(f"\n[Error] Unexpected error saving game: {e}")

def delete_save():
    """Deletes the save file safely."""
    try:
        if os.path.exists(SAVE_FILE):
            os.remove(SAVE_FILE)
    except PermissionError:
        print("\n[Error] Could not delete save file: Permission denied.")
    except Exception as e:
        print(f"\n[Error] Could not delete save file: {e}")

def log_history(result):
    """Appends game results to history safely."""
    try:
        with open(HISTORY_FILE, "a") as f:
            f.write(result + "\n")
    except IOError as e:
        print(f"\n[Warning] Could not update history log: {e}")

def show_history():
    """Shows the game history safely."""
    try:
        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, "r") as f:
                content = f.read()
                if content.strip():
                    print("\n=== PAST GAME RESULTS ===")
                    print(content)
                    print("=========================")
                else:
                    print("\n[!] History file exists but is empty.")
        else:
            print("\n[!] No history found yet.")
    except Exception as e:
        print(f"\n[Error] Could not read history: {e}")
    
    # Pause so the user can actually read the history before the menu clears it
    input("\nPress Enter to return to menu...")

def get_word_by_difficulty(level):
    try:
        if level == "easy": return rnd.choice(EASY_WORDS)
        elif level == "medium": return rnd.choice(MEDIUM_WORDS)
        elif level == "hard": return rnd.choice(HARD_WORDS)
    except IndexError:
        print("\n[Error] Word list is empty!")
        return None
    return None

# --- Core Game Logic ---
def play_level(state):
    secret_word = state['secret_word']
    
    print(f"\n--- Level: {state['difficulty'].upper()} ---")
    print("Type 'MENU' to pause and return to the main menu.")
    
    while True:
        try:
            guess = input(f"Attempt #{state['attempts'] + 1} - Enter guess: ").strip().lower()
        except EOFError:
            # Handles if input stream is forcibly closed
            print("\nInput stream closed. Exiting...")
            return

        if not guess:
            print("Please enter a valid word.")
            continue
        
        # 1. Check for Pause
        if guess == "menu":
            save_game(state)
            print("Game saved. Returning to menu...")
            return

        state['attempts'] += 1

        # 2. Check for Win
        if guess == secret_word:
            print(f"\n[SUCCESS] Congratulations! You guessed '{secret_word}' in {state['attempts']} attempts.")
            log_history(f"WON - Word: {secret_word} - Attempts: {state['attempts']} - Level: {state['difficulty']}")
            delete_save() 
            input("Press Enter to continue...")
            return

        # 3. Generate Hint
        try:
            hint = ""
            for i in range(len(secret_word)):
                if i < len(guess) and guess[i] == secret_word[i]:
                    hint += guess[i]
                else:
                    hint += "*"
            print(f"Hint: {hint}")
        except Exception as e:
            print(f"[Error] Problem generating hint: {e}")
        
        save_game(state)

# --- Main Menu Logic ---
def new_game():
    while True:
        lvl = input("\nChoose level (easy, medium, hard): ").strip().lower()
        
        if lvl not in ['easy', 'medium', 'hard']:
            print("Invalid level. Please type 'easy', 'medium', or 'hard'.")
            continue

        word = get_word_by_difficulty(lvl)
        if word:
            state = {"secret_word": word, "attempts": 0, "difficulty": lvl}
            play_level(state)
            break

def resume_game():
    state = load_save()
    if state and isinstance(state, dict) and 'secret_word' in state:
        print(f"\nResuming game... (Word length: {len(state['secret_word'])})")
        play_level(state)
    else:
        print("\n[!] No valid saved game found.")
        input("Press Enter to continue...")

def restart_game():
    state = load_save()
    if state:
        state['attempts'] = 0
        print("\nRestarting level from scratch...")
        play_level(state)
    else:
        print("\n[!] No active game to restart.")
        input("Press Enter to continue...")

def clear_history():
    try:
        if os.path.exists(HISTORY_FILE):
            os.remove(HISTORY_FILE)
            print("\nGame history deleted.")
        else:
            print("\nNo history found.")
        
        if os.path.exists(SAVE_FILE):
            choice = input("Delete active saved game too? (y/n): ").lower()
            if choice == 'y':
                delete_save()
                print("Active save deleted.")
    except Exception as e:
        print(f"\n[Error] Could not clear data: {e}")
    
    input("Press Enter to continue...")

def main():
    try:
        while True:
            clear_screen()
            print("=================================")
            print("   PASSWORD GUESSING GAME PRO    ")
            print("=================================")
            
            save_exists = os.path.exists(SAVE_FILE)
            status = "[ACTIVE SAVE FOUND]" if save_exists else ""
            
            print(f"1. New Game")
            print(f"2. Resume Game {status}")
            print(f"3. Restart Level (Reset attempts)")
            print(f"4. Clear History")
            print(f"5. Show History")
            print(f"6. Quit")
            
            try:
                choice = input("\nSelect an option (1-6): ").strip()
            except KeyboardInterrupt:
                # Handles Ctrl+C in the menu
                print("\n\nForce Quit Detected. Goodbye!")
                break

            if choice == '1':
                if save_exists:
                    confirm = input("Overwrite saved game? (y/n): ").lower()
                    if confirm != 'y': continue
                new_game()
            elif choice == '2':
                resume_game()
            elif choice == '3':
                restart_game()
            elif choice == '4':
                clear_history()
            elif choice == '5':
                show_history()
            elif choice == '6':
                print("Thanks for playing!")
                break
            else:
                print("Invalid selection.")
                
    except KeyboardInterrupt:
        print("\n\nGame interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n[CRITICAL ERROR] The game crashed: {e}")

if __name__ == "__main__":
    main()