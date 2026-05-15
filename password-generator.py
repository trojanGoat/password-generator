"""password-generator: A secure password generation tool with CLI and GUI interfaces."""

import datetime
import argparse
import sys
import engine

def parse_args():
    parser = argparse.ArgumentParser(description="Simple Terminal Password Generator")
    parser.add_argument("-n", "--number", type=int, default=1, help="Number of passwords to generate")
    parser.add_argument("-l", "--length", type=int, help="Length of the password (for random mode)")
    parser.add_argument("-f", "--file", type=str, help="File to save passwords to")
    parser.add_argument("-s", "--style", type=str, choices=["random", "passphrase", "sentence"], default="passphrase", help="Password generation style")
    parser.add_argument("-w", "--words", type=int, default=4, help="Number of words to use (for passphrase and sentence modes)")
    parser.add_argument("--leetspeak", action="store_true", help="Use leetspeak in sentence mode")
    parser.add_argument("--capitalize", action="store_true", help="Randomly capitalize words in passphrase mode")

    try:
        args, unknown = parser.parse_known_args()
        
        # Validate numeric arguments
        if args.number <= 0:
            raise ValueError("Number of passwords must be a positive integer.")
        if args.length is not None and args.length <= 0:
            raise ValueError("Password length must be a positive integer.")
        if args.words <= 0:
            raise ValueError("Number of words must be a positive integer.")

    except Exception as e:
        print(f"Error parsing arguments: {e}")
        sys.exit(1)

    if len(sys.argv) == 1:
        print("--- Interactive Password Generator ---")
        try:
            while True:
                num_str = input("How many passwords would you like to generate? (default: 1): ").strip()
                if not num_str:
                    args.number = 1
                    break
                try:
                    val = int(num_str)
                    if val <= 0:
                        print("Please enter a positive integer.")
                        continue
                    args.number = val
                    break
                except ValueError:
                    print("Invalid input. Please enter a positive integer.")

            print("\nSelect password style:")
            print("1. random")
            print("2. passphrase")
            print("3. sentence")
            while True:
                style_choice = input("Choice (1-3, default: 2): ").strip()
                if not style_choice:
                    args.style = "passphrase"
                    break
                if style_choice == '1':
                    args.style = "random"
                    break
                elif style_choice == '3':
                    args.style = "sentence"
                    break
                elif style_choice == '2':
                    args.style = "passphrase"
                    break
                else:
                    print("Invalid choice. Please select 1, 2, or 3.")

            if args.style == "random":
                while True:
                    len_str = input("Enter password length (e.g., 16): ").strip()
                    if not len_str:
                        args.length = 16
                        break
                    try:
                        val = int(len_str)
                        if val <= 0:
                            print("Please enter a positive integer.")
                            continue
                        args.length = val
                        break
                    except ValueError:
                        print("Invalid input. Please enter a positive integer.")
            elif args.style == "passphrase":
                while True:
                    words_str = input("Enter number of words (e.g., 4): ").strip()
                    if not words_str:
                        args.words = 4
                        break
                    try:
                        val = int(words_str)
                        if val <= 0:
                            print("Please enter a positive integer.")
                            continue
                        args.words = val
                        break
                    except ValueError:
                        print("Invalid input. Please enter a positive integer.")
                
                while True:
                    cap_input = input("Randomly capitalize words? (y/n, default: n): ").strip().lower()
                    if not cap_input:
                        args.capitalize = False
                        break
                    if cap_input in ['y', 'n']:
                        args.capitalize = (cap_input == 'y')
                        break
                    else:
                        print("Please enter 'y' or 'n'.")

            elif args.style == "sentence":
                while True:
                    words_str = input("Enter number of words (e.g., 4): ").strip()
                    if not words_str:
                        args.words = 4
                        break
                    try:
                        val = int(words_str)
                        if val <= 0:
                            print("Please enter a positive integer.")
                            continue
                        args.words = val
                        break
                    except ValueError:
                        print("Invalid input. Please enter a positive integer.")
                
                while True:
                    leet_input = input("Use leetspeak? (y/n, default: n): ").strip().lower()
                    if not leet_input:
                        args.leetspeak = False
                        break
                    if leet_input in ['y', 'n']:
                        args.leetspeak = (leet_input == 'y')
                        break
                    else:
                        print("Please enter 'y' or 'n'.")

            save_file = input("\nSave to file? (y/n, default: n): ").strip().lower()
            if save_file == 'y':
                args.file = input("Enter filename (e.g., passwords.txt): ").strip()
                if not args.file:
                    print("No filename provided. Not saving to file.")
                    args.file = None
                elif not args.file.lower().endswith('.txt'):
                    args.file += '.txt'

        except ValueError as e:
            print(f"Input error: {e}")
        except EOFError:
            print("\nInput cancelled.")
            sys.exit(0)
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            sys.exit(1)

    if args.length is None:
        args.length = 16
    
    return args

def main() -> None:
    try:
        args = parse_args()
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if args.style == "random":
            passwords = [engine.generate_password(args.length) for _ in range(args.number)]
        elif args.style == "passphrase":
            passwords = [engine.generate_passphrase(args.words, randomize_caps=args.capitalize) for _ in range(args.number)]
        elif args.style == "sentence":
            passwords = [engine.generate_sentence_mode(args.words, use_leetspeak=args.leetspeak) for _ in range(args.number)]
        else:
            passwords = [engine.generate_password(args.length) for _ in range(args.number)]

        for i, pwd in enumerate(passwords, 1):
            print(f"{i}: {pwd}")

        saved_path = engine.save_passwords(passwords, args.file, timestamp)
        if saved_path:
            print(f"\nPasswords saved to {saved_path}")

    except Exception as e:
        print(f"A critical error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
