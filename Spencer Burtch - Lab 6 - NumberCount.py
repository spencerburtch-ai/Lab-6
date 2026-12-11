# Spencer Burtch - Lab 6 - NumberCount.py

#This creates a function named numberCount(). Its job is to count from a starting number to an ending number using a step value chosen by the user.
#input() gets the value as a string.
#int() converts the string into an integer.
def numberCount():
    startValue = int(input("Enter a start value: "))
    endValue = int(input("Enter an end value: "))
    stepValue = int(input("Enter a step value: "))
    #Checks if the step value is 0, if it is it will print a message and return to the main function.
    if stepValue == 0:
        print("The step value cannot be 0.")
        return
     #If statement to check if the step value is moving from the start value toward the end value. If it is not, it will print a message and
     #return it to the main function. This is done by checking if the start value is less than the end value.
    if (startValue < endValue and stepValue < 0) or (
        startValue > endValue and stepValue > 0
    ):
        print("The step value must move from the start value toward the end value.")
        return
     #While loop to count from the start value to the end value using the step value. It will print the current value and then add the step value to it.
    currentValue = startValue
    while (stepValue > 0 and currentValue <= endValue) or (
        stepValue < 0 and currentValue >= endValue
    ):
        print(currentValue)
        currentValue += stepValue

#While loop to keep the program running use an input command to ask the user if they want to run the program again. 
runAgain = "yes"
while runAgain.lower() in ("yes", "y"):
    numberCount()
    runAgain = input("Would you like to run again? (yes/no): ").strip()
