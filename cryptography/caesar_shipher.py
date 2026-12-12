SYMBOLS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxz1234567890 !?.'

def caesar_cipher():
    mode=input("Rezhim(enc/decrypt): ").lower()
    message = input("Khabarlama zhaz: ")
    kilt = int(input("Kiltti engiz: "))

    translated = ''

    for symbol in message:
        if symbol in SYMBOLS:
            symbol_index = SYMBOLS.find(symbol)

            if mode == 'encrypt' :
                new_index = symbol_index + kilt

            elif mode == 'decrypt':
                new_index = symbol_index - kilt
                
            else:
                print("Durys rejim engiz!")
                return
            
            new_index = new_index % len(SYMBOLS)
            translated += SYMBOLS[new_index]

        else:
            translated += symbol
            
    print(f"Natizhe: {translated}")
if __name__ == "__main__":
   caesar_cipher()
