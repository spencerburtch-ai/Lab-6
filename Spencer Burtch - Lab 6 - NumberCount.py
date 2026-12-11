# Spencer Burtch - Lab 6 - NumberCount.py


def numberCount():
    startValue = int(input("Enter a start value: "))
    endValue = int(input("Enter an end value: "))
    stepValue = int(input("Enter a step value: "))

    if stepValue == 0:
        print("The step value cannot be 0.")
        return

    if (startValue < endValue and stepValue < 0) or (
        startValue > endValue and stepValue > 0
    ):
        print("The step value must move from the start value toward the end value.")
        return

    currentValue = startValue
    while (stepValue > 0 and currentValue <= endValue) or (
        stepValue < 0 and currentValue >= endValue
    ):
        print(currentValue)
        currentValue += stepValue


runAgain = "yes"
while runAgain.lower() in ("yes", "y"):
    numberCount()
    runAgain = input("Would you like to run again? (yes/no): ").strip()
