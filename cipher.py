alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

direction = input("Type 'encode' to encrypt the message and type 'decode' to decrypt it: \n").lower()
text = input("Type your message: \n").lower()
shift = int(input("What is your shift number: \n"))

# Create a function that encypts a word

def cesar(original_text, shift_amount, encode_or_decode):

    output_text = ""

    for letter in original_text:

        if encode_or_decode == "decode":
            shifted_position *= -1

        shifted_position = alphabet.index(letter) + shift_amount
        shifted_position %= len(alphabet)
        output_text += alphabet[shifted_position]

    print(f"Here is the {encode_or_decode}d text text: {output_text}")

cesar(original_text=text, shift_amount=shift, encode_or_decode=direction)



