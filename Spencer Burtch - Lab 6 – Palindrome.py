# Spencer Burtch - Lab 6 - Palindrome.py

#define a functio that will check if a word is a palindrome
def isPalindrome(text):
    #convert the text to lowercase and initialize two pointers
    text = text.lower()
    #Left pointer starts at the beginning of the string, right pointer starts at the end of the string
    leftIndex = 0
    rightIndex = len(text) - 1
    #While loop to check if the characters at the left and right pointers are equal, if not it will return false
    #If they are equal, it will move the pointers closer to the center of the string and continue checking until the pointers meet or cross
    while leftIndex < rightIndex:
        if text[leftIndex] != text[rightIndex]:
            return False
        leftIndex += 1
        rightIndex -= 1

    return True

#Define the main function that will ask the user if they want to run the program again and will call the isPalindrome function
#to check if the user's input is a palindrome
def main():
    runAgain = "yes"
    #while loop to keep running the program until the user inputs something other than "yes" or "y"
    while runAgain.lower() in ("yes", "y"):
        userText = input("Enter a word: ")
        #If statement to check if the user's input is a palindrome and prints the appropriate message
        if isPalindrome(userText):
            print("That is a palindrome.")
        #Else statement to print a message if the user's input is not a palindrome.
        else:
            print("That is not a palindrome.")
            #Runagain function that uses strip to remove any whitespace from the user's input and will check if the user wants to run the program again.
        runAgain = input("Would you like to run again? (yes/no): ").strip()


main()
