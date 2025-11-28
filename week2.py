#task11
fahrenheit = float(input("Please type in temperature (F): "))
celsius = float((fahrenheit - 32) / 1.8)
print(f"{fahrenheit} degrees Fahrenheit equals {celsius} degrees Celsius.")
if celsius < 0 :
    print("Brr! It`s cold in here!")

#task12
wage = float(input("How much do you earn an hour? "))
hours = float(input("How many hours do you work in a day? "))
day = input("Day of the week: ")
if day == "sunday" :
    print(wage * hours * 2)
else :
    print(wage * hours)

#task13
age = int(input("How old are you? "))
if age < 18 :
    print("You can`t play this game.")
if age >= 18 :
    print("Here you go. Have fun!")
if age >= 45 :
    print("You are too old for this sh*t.")

#task14
number1 = int(input("Type the first number: "))
number2= int(input("Type the second number: "))
if number1>number2 :
    print(f"First one is greater ({number1}>{number2})")
elif number1 == number2 :
    print(f"These are equal ({number1}={number2})")
else :
    print(f"Second one is greater ({number2}>{number1})")

#task15
game1 = input("Enter your first game: ")
game2 = input("Enter your second game: ")
if game1 > game2:
    print(f"{game1} comes alphabetically last.")
else:
    print(f"{game2} comes alphabetically last.")

#task16
com = input("Please enter the community that you belong to: ")
if com == "NCR" or com == "Brotherhood of Steel" or com == "Caesar`s Legion" or com == "Great Khans" or com == "Vault Dweller":
    print("You`re belong to Fallout Universe.")
else:
    print("Nope, you are not belong to Fallout Universe.")

#task17
point = int(input("How many points (0-100): "))
if point < 0:
    print("Grade: You what?")
elif point >= 0 and point <= 49:
    print("Grade: Fail")
elif point >= 50 and point <= 59:
    print("Grade: 1")
elif point >= 60 and point<= 69:
    print("Grade: 2")
elif point >= 70 and point<= 79:
    print("Grade: 3")
elif point >= 80 and point <= 89:
    print("Grade: 4")
elif point >= 90 and point <=100:
    print("Grade: 5")
else:
    print("Grade: Impossible!")

#task18
numbb1=int(input("Enter a number"))
if numbb1 % 3 ==0  and numbb1 % 5 == 0 :
    print("FizzBuzz")
elif numbb1 % 5 ==0 :
    print("buzz")
elif numbb1 % 3 ==0:
    print("fizz")

#task19
number = int(input("Please type in a number: "))
if number > 0 and number % 2 == 0 :
    print("The number is even")
elif number % 2 != 0 and number > 0  :
    print("The number is odd")
elif number <= 0 :
    print("The number is negative or zero")

#task20
year=int(input("Year? "))
if year % 400 == 0:
    print("That year is a leap year.")
elif year % 100 == 0:
    print("That year is not a leap year.")
elif year % 4 == 0:
    print("That year is a leap year.")