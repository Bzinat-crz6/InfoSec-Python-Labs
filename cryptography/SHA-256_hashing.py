import hashlib

message = "Hello World!"

sha256_hash = hashlib.sha256(message.encode()).hexdigest()

print("SHA-256 хэш мани:", sha256_hash)
