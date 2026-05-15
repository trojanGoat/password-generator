import secrets
import string
import datetime
import os

ADJECTIVES = ["brave", "calm", "clever", "dark", "eager", "fast", "gentle", "happy", "icy", "jolly", "kind", "loud", "mighty", "noble", "old", "proud", "quiet", "rapid", "strong", "tough", "unique", "vast", "wise", "young"]
NOUNS = ["eagle", "bear", "cat", "dog", "elephant", "fox", "giraffe", "horse", "iguana", "jackal", "kangaroo", "lion", "monkey", "newt", "owl", "panda", "quail", "rabbit", "snake", "tiger", "unicorn", "vulture", "wolf", "zebra"]
VERBS = ["acts", "bounces", "climbs", "dances", "eats", "flies", "glows", "hops", "jumps", "kicks", "leaps", "moves", "naps", "runs", "sleeps", "talks", "uses", "visits", "walks", "yells", "zips"]

def generate_password(length: int) -> str:
    """Generates a cryptographically strong random password (random mode)."""
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(alphabet) for _ in range(length))

def generate_passphrase(num_words: int, randomize_caps: bool = False) -> str:
    """Generates a passphrase by joining random words with hyphens."""
    words = []
    for _ in range(num_words):
        word = secrets.choice(ADJECTIVES + NOUNS + VERBS)
        if randomize_caps and secrets.choice([True, False]):
            word = word.capitalize()
        words.append(word)
    return "-".join(words)

def generate_sentence_mode(num_words: int, use_leetspeak: bool = False) -> str:
    """Generates a password by extracting characters from a random sentence."""
    sentence_words = []
    for _ in range(num_words):
        word = secrets.choice(ADJECTIVES + NOUNS + VERBS)
        sentence_words.append(word)
    
    sentence_chars = "".join(word[0] for word in sentence_words)
    
    if use_leetspeak:
        leetspeak_map = {'a': '@', 's': '5', 'i': '1', 'o': '0', 't': '7', 'e': '3'}
        new_password = ""
        for char in sentence_chars.lower():
            new_password += leetspeak_map.get(char, char)
        return new_password
    
    return sentence_chars

def save_passwords(passwords: list[str], file_name: str | None, timestamp: str) -> str | None:
    """Saves passwords to a timestamped file within a date-named directory."""
    if not file_name:
        return None

    # Ensure file has .txt extension
    if not file_name.lower().endswith('.txt'):
        file_name += '.txt'

    # Create a directory for the current date (YYYY-MM-DD)
    try:
        date_dir = datetime.datetime.now().strftime("%Y-%m-%d")
        if not os.path.exists(date_dir):
            os.makedirs(date_dir)
    except OSError as e:
        print(f"Error creating directory: {e}")
        return None
    
    # Path to the file within the date folder
    base_file_path = os.path.join(date_dir, file_name)

    # Add timestamp to filename to prevent overwriting
    name, ext = os.path.splitext(base_file_path)
    timestamp_suffix = datetime.datetime.now().strftime("%H%M%S")
    final_file_path = f"{name}_{timestamp_suffix}{ext}"

    try:
        with open(final_file_path, "a") as f:
            for i, pwd in enumerate(passwords, 1):
                f.write(f"[{timestamp}] Password {i}: {pwd}\n")
        return final_file_path
    except IOError as e:
        print(f"Error writing to file {final_file_path}: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred while saving: {e}")
        return None
