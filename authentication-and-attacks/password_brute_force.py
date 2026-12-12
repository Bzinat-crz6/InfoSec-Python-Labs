import itertools
import string

target_password = "bb"

characters = string.ascii_lowercase + string.digits

for length in range(1,3):
    for guess in itertools.product(characters, repeat=length):
        guess_password = "".join(guess)
        print(f"Tecserilude: {guess_password}")

        if guess_password == target_password:
            print(f"\n[Yes] Parol tabyldy: {guess_password}")
            exit()
