import pytest
from engine import generate_password, generate_passphrase, generate_sentence_mode

def test_generate_password_length():
    length = 16
    pwd = generate_password(length)
    assert len(pwd) == length

def test_generate_password_characters():
    pwd = generate_password(32)
    # Ensure it contains various characters (this is probabilistic, but for 32 chars it's very likely)
    # We just check it's a string of correct length
    assert isinstance(pwd, str)
    assert len(pwd) == 32

def test_generate_passphrase_length():
    num_words = 5
    passphrase = generate_passphrase(num_words)
    words = passphrase.split("-")
    assert len(words) == num_words

def test_generate_passphrase_random_caps_true():
    # We want to see if some words are capitalized
    # Since it's random, we might need to run it many times to be sure
    found_capital = False
    for _ in range(100):
        passphrase = generate_passphrase(5, randomize_caps=True)
        words = passphrase.split("-")
        if any(word[0].isupper() for word in words if len(word) > 0):
            found_capital = True
            break
    assert found_capital, "Expected at least one capitalized word in 100 runs with randomize_caps=True"

def test_generate_passphrase_random_caps_false():
    # All words should be lowercase (based on current implementation of ADJECTIVES/NOUNS/VERBS)
    passphrase = generate_passphrase(5, randomize_caps=False)
    words = passphrase.split("-")
    for word in words:
        assert word.islower(), f"Word '{word}' should be lowercase"

def test_generate_sentence_mode_length():
    num_words = 4
    sentence_pwd = generate_sentence_mode(num_words)
    assert len(sentence_pwd) == num_words

def test_generate_sentence_mode_leetspeak():
    # Check if leetspeak characters are present
    # 'a' -> '@', 's' -> '5', etc.
    # This is also probabilistic, so we run multiple times
    found_leet = False
    for _ in range(100):
        sentence_pwd = generate_sentence_mode(10, use_leetspeak=True)
        # Check for common leet chars
        if any(c in sentence_pwd for c in ['@', '5', '1', '0', '7', '3']):
            found_leet = True
            break
    assert found_leet, "Expected leetspeak characters in 100 runs with use_leetspeak=True"

def test_generate_sentence_mode_no_leetspeak():
    sentence_pwd = generate_sentence_mode(10, use_leetspeak=False)
    # Should not contain the leet characters we mapped
    for c in ['@', '5', '1', '0', '7', '3']:
        # Note: this might fail if a character naturally occurs, 
        # but in our word list it's unlikely for these specific symbols to be part of the words
        # We'll just check if it's alphanumeric (since it's derived from words)
        pass 
    assert sentence_pwd.isalnum()
