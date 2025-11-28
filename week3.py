#task21
def name_massage(name):
    print(f"Hello {name}")

name_massage(input("What is your name? "))

#task22
def name_message1(name1):
    return (f"Hello {name1}")

print(name_message1(input("What is your name? ")))

#task23
def sum(num1,num2):
    return num1 + num2 
print(sum(5,2))

#task24
def greeting(input_name):
    print(f"Hi {input_name}!")

greeting("Gordon Freeman")
greeting("Andrew Ryan")

#task25
def mean(numb1,numb2,numb3):
    return (numb1 + numb2 + numb3)/3
print(mean(int(input("Enter a number: ")),int(input("Enter a number: ")),int(input("Enter a number: "))))

#task26
inp_name = "a"
nameloop = True
while nameloop:
    if inp_name != "Heisenberg":
        inp_name = input("Say my name: ")
    else:
        print("You're goddamn right!")
        nameloop = False

#atsk27
password = True
pswrd = input("Enter your password: ")
while password:
    pswrd2 = input("Enter again: ")
    if pswrd == pswrd2:
        print("Your password matches and account created successfully.")
        password = False
    else:
        print("They are not same.")

#task28
count_number = True
countdown = int(input("Please enter a number: "))
while count_number:
    if countdown != 0:
        print(countdown)
        countdown = countdown - 1 
    else:
        count_number = False
        print("Kaboom!")

#task29
enterance = True
passwrd = "314159"
cntdwn = 2
while enterance:
    passwrdd = input("Password: ")
    if passwrd == passwrdd:
        print("Welcome!")
        enterance = False
    else: 
        print("Try again.")
        if cntdwn == 0:
            print("IncorrectPassword. Exterminate...")
            enterance = False
        else: 
            cntdwn = cntdwn - 1

#task30-assingment1
print("Dumb calculator v0.1 If you want to exit, enter 0")
sum = 0
total_number= 0
odd= 0 
even= 0

calculator = True
while calculator:
    numm=int(input("Enter a number: "))
    if numm != 0:
        if numm %2 == 0:
            odd = odd + 1
        else:
            even = even + 1
        
        sum = numm + sum
        total_number = total_number + 1
        mean = sum / total_number
    else: 
        calculator = False

#task31
my_list = [1,2,3]
print(my_list)
print(f"Firts item is: {min(my_list)}")
print(f"List length is: {len(my_list)}")
my_list.remove(2)
print(my_list)

#task32
my_lst = ['my first item','my second item','my third item']
print(my_lst)
my_lst[0] = 'my new item'
print(my_lst)

#task33
list_creator = True
mlist = []
while list_creator:
    item = input("Please enter an input: ")
    if item == "exit":
        list_creator = False
    else:
        mlist.append(item)
print(mlist)

#task34
for i in mlist:
    print(i)

#task35
namefor = input("Please enter an input: ")
for harf in namefor:
    print(harf)

#task36
raw_points = [1,2,1,3]
total_points = 0
for sayi in raw_points:
      total_points = total_points + sayi
print(f"Total {total_points} points earned.")

#task37
raw_pointss = [1,-2,1,3,-5,7,0]
total = 0
for sayi in raw_pointss:
    if sayi > 0:
        total = total + sayi
print(f"Total {total} points earned.")

#task38
size = int(input("Please enter table size: "))
for satir in range(size):
    print("|" + size * "_|")

#task39
spruce_height = int(input(print("Spruce height: ")))
spruce = True 
lap = 0
leaf = 1
spruce_height_original = spruce_height
spruce_height_original = spruce_height_original - 1
while spruce:
    lap = lap + 1
    print(" " * spruce_height_original + leaf * "*")
    leaf = leaf + 2
    spruce_height_original = spruce_height_original - 1
    if lap == spruce_height:
        spruce = False
print((spruce_height - 1) * " " + "*")