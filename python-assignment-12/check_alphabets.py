
def check_vowel(ch):
    if ch.lower() in ("a", "e", "i", "o", "u"):
        return True

def main():
    ch = str(input("Enter the character: "))
    is_vowel = check_vowel(ch)    
    if(is_vowel):
        print(f"The charcter {ch} is Vowel")
    else:    
        print(f"The charcter {ch} is Consonant")

if __name__ == "__main__":
    main()
