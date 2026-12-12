SYMBOLS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxz1234567890 !?.'

message = input("Zashifrovannyi text: ")

print("Vzlom bastaldy...")

for key in range(len(SYMBOLS)):
    translated = ''

    for symbol in message:
        if symbol in SYMBOLS:
            symbolIndex = SYMBOLS.find(symbol)
            newIndex = symbolIndex - key
            newIndex = newIndex % len(SYMBOLS)
            translated += SYMBOLS[newIndex]
        else:
            translated += symbol

    print("Kilt", key, ":", translated)
