"""
cipher.py — Caesar Cipher encrypt and decrypt logic
"""

def caesar_encrypt(text, shift):
    """
    Encrypt text using Caesar Cipher.
    Each letter is shifted forward by 'shift' positions.
    Numbers and symbols stay the same.
    """
    result = ""
    shift  = shift % 26  # shift 26 = no change

    for char in text:
        if char.isalpha():
            # uppercase A=65, lowercase a=97
            base   = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char  # numbers, spaces, symbols unchanged

    return result


def caesar_decrypt(text, shift):
    """
    Decrypt text using Caesar Cipher.
    Simply encrypt with the reverse shift.
    """
    return caesar_encrypt(text, 26 - (shift % 26))