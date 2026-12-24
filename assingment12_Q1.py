
def check(ch):
    if ch in "aeiouAEIOU":
        return "Vowel"
    elif ch.isalpha():
        return "Consonant"
    else:
        return "Not an alphabet"


def main():
    var = input("Enter a character: ")
    ans = check(var)
    print(ans)


if __name__ == "__main__":
    main()
