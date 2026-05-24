import itertools
import string
import hashlib
import time

original_password = "P@ss!"
target_hash = hashlib.sha256(original_password.encode()).hexdigest()

characters = string.ascii_letters + string.digits + string.punctuation

def check_password(guess):
    guess_hash = hashlib.sha256(guess.encode()).hexdigest()
    return guess_hash == target_hash

def brute_force_attack(max_length):
    attempts = 0
    start_time = time.time()

    for length in range(1, max_length + 1):
        for guess_tuple in itertools.product(characters, repeat=length):
            attempts += 1
            guess = ''.join(guess_tuple)
            if check_password(guess):
                duration = time.time() - start_time
                print(f"[+] Password found: {guess}")
                print(f"[+] Attempts: {attempts}")
                print(f"[+] Time taken: {duration:.2f} seconds")
                return
            if attempts % 100000 == 0:
                print(f"[*] {attempts} attempts made... still trying.")

    print("[-] Password not found.")

brute_force_attack(max_length=5)