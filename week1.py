#fisrt programming task
print("Robins will wear their feathery fire,")
print("Whistling their whims on a low fence-wire")
print("And not one will know of the war")
print("not one")

#task1
print("hours in a week:" , 24*7)
print("Minutes in a week:" , 24*60*7)
print("Seconds in a week:" , 24*60*60*7)

#task2
name = input("What is your name")
print("your name is:" + name)
email_address = input("What is your email address?")
print("your email address is:" + email_address)
nickname = input("What is your nickname?")
print("your nickname is:" + nickname)

#task3
name1 = input("What is hero's name?")
victim = input("What is victim's name?")
print(f"Thank you {name1}!")
print(f"But our {victim} is in another castle!")

#task4
name2 = input("What is your name?")
age = input("How old are you?")
city = input("What is your city?")
print("Hi " + name2 , ", you are " + age , "years old. You live in " + city , ".")

#task5
name3 = input("What is your name?")
age2 = input("How old are you?")
skill = "python"
level = "beginner"
skill2 = "2d art"
level2 = "beginner"
lower = 2000
upper = 3000
print(f"My name is {name3}, I am {age2} years old.")
print("My skills are")
print(f"- {skill} ({level})")
print(f"- {skill2} ({level2})")
print("My salary expectation is {lower} - {upper} euros/month")

#task6
number1 = int(input("Enter your first number: "))
number2 = int(input("Enter your second number: "))
print(f"number 1 is: {number1}")
print(f"number 2 is: {number2}")
print(f"{number1} + {number2} = {number1 + number2}")
print(f"{number1} - {number2} = {number1 - number2}")
print(f"{number1} * {number2} = {number1 * number2}")
print(f"{number1} / {number2} = {number1 / number2}")

#task7
height = int(input("Enter your height(cm)"))
weight = int(input("Enter your weight(kg)"))
print(f"Your BMI is {weight / ((height / 100) ** 2)}")

#task8
game = input("What is the game's name: ")
gameage = int((input("Which year was this game released: ")))
year = int(input("Which year is this: "))
x = (year) - (gameage)
print(f"{game} is {x} years old.")

#task9
numberx = int(input("Please type in the first number: "))
numbery = int(input("Please type in the second number: "))
numberz = int(input("Please type in the third number: "))
product = numberx * numbery * numberz 
print(f"The product is {product}.")

#task10
eatingtime = int(input("How many times a week do you eat at the student cafeteria?"))
price = int(input("The price of a typical student lunch?"))
groceries = int(input("How much money do you spend on groceries in a week?"))
print("Average food expenditure:")
Daily = eatingtime * price / 7 + groceries / 7 
print(f"Daily: {Daily}")
print(f"Weekly: {(Daily) * 7}")
print(f"Monthly: {(Daily) * 30}")
input("Please press enter to end this command.")