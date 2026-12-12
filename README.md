# InfoSec-Python-Labs

My Python lab works from Information Security courses at Satbayev University. Here I practiced basic encryption, password hashing, brute-force attacks, and error-correcting codes.

## Folders & Files

### `cryptography/`
* `caesar_cipher.py` — encrypts and decrypts text using the Caesar cipher.
* `caesar_brute_force.py` — tries all possible keys to break a Caesar-encrypted message.
* `RSA_encryption.py` — basic RSA implementation (GCD, modular inverse, public/private keys, encrypt & decrypt).
* `SHA-256_hashing.py` — generates a SHA-256 hash for a given text using `hashlib`.

### `authentication-and-attacks/`
* `user_auth_hash.py` — simple `User` class that stores and checks passwords as SHA-256 hashes instead of plain text.
* `password_brute_force.py` — small example showing how short passwords can be cracked using `itertools`.
* `custom_password_generator.py` — generates a password from three seed words by shifting letters in the alphabet.

### `error-correction/`
* `hamming_code.py` — Hamming (12,8) code that calculates parity bits and finds the position of a 1-bit error.

## Tools Used
* Python 3 (`hashlib`, `itertools`, `string`, `math`)
