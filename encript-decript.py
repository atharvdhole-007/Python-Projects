alpha = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def encrypt(text, shift):
    en_text = ""
    for letter in text:
        idx = alpha.index(letter)
        idx += shift

        if(idx > 25):
            idx = idx % 25
            idx -= 1
            
        en_text += alpha[idx]

    return print(en_text)

def decrypt(text_en, shift_en):
    de_text = ""
    for letter in text_en:
        idx = alpha.index(letter)
        idx -= shift_en

            
        de_text += alpha[idx]
        # print(alpha[idx])

    return print(de_text)

while(1):
    direc = input("Enter 'encode' to encrypt and 'decode' to decrypt a message: ").lower()

    if(direc == 'encode'):
        text = input("Type your msg: ").lower()
        shift = int(input("Enter a shift num: "))

        encrypt(text, shift)

    elif(direc == 'decode'):
        text_en = input("Type your msg: ").lower()
        shift_en = int(input("Enter a shift num: "))
        decrypt(text_en, shift_en)
    else:
        print("Invalid Operation")
        break