word = input("enter a palindrome:") # input() takes input of the user and stores in word
#length = len(word) #it measures the length of the word variable

def palindrome(sequence): #defining a function and sequence is a parameter,

    space = sequence.replace(" ","").lower().replace(",","").replace(".","") # Using replace() function to replace commas, fullstop,and spaces


    if space == space[::-1]: #comparing the defined function with space with its python slice which reverses the string (space[::-1] start:stop:step)
        print("yes its a palindrome")# prints "yes its a palindrome" if true
    else:
        print("NO its not a palindrome")# prints "no its not a palindrome" if false

palindrome(word)

#############################################################################

#sridhar bracket
stack = input("Enter a stack")
#length = len(stack)
def paranthesis(sequence):
    #starting with count as 0
    count = 0
    #For loop to check characters in the inout sequence
    for char in sequence:
        #if the character is "(" count will be incremented by 1
        if char == '(':
            count += 1
        #if the character is  ")" count will be decreased by  1
        elif char == ')':
            count -= 1
        #the function returns the count value 
    return count
    #if loop for checking the count
    #if the count is 0 that means the brackets match, loop retuns True.
    #if the count is greater or lesser than 0 then the loop returns False.
if  paranthesis(stack) ==0:
        print("True")
else:
        print("False")



##########################################################################


def parenthesis(s):#defining a function
    # if the string is empty then the brackets count is zero this condition also returns true
    return s.count('(') == s.count(')')# checks if brackets count match

while True:
    word = input("Enter a string with parenthesis:")# takes input from user
    print(parenthesis(word))# prints the boolean