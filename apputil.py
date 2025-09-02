word = input("Enter the palindrome:")
length = len(word)


def palindrome(sequence):

    space = sequence.replace(" ","").lower().replace(".","").replace(",","")
    
    if space == space[::-1]:
        print("this is a palindrome")
    else:
        print("this is not a palindrome")


palindrome(word)

