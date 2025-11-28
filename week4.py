#task40
rep = int(input("How many repetition for ""li"": "))
city = input("Which word: ")
print(f"{city}{rep * "li"}lerle")

#task41
word1 = input(print("First word: "))
word2 = input(print("Second word: "))
if len(word1) > len(word2):
    print(word1)
elif len(word2) > len(word1):
    print(word2)
elif len(word1) == len(word2):
    print("Their lenght are same")

#task42
inpt = input(print("Your input: "))
print(f"*{inpt}*")

#task43
yourinpt = input(print("Your input: "))
print(yourinpt)
print(len(yourinpt) * "-")

#task44
inptt = input("Your input: ")
ornament = int((18 - len(inptt)) / 2)
if len(inptt) > 18:
    print("Max input length would be 18.")
    inptt = input("Your input: ")
    ornament = int((18 - len(inptt)) / 2)
print(20 * "-")
print("|" + ornament * ">" + inptt + ornament * "<" + "|")
print(20 * "-")

#task45
string = input("Please enter a string:")
int1 = int(input("Please enter a integer:"))
int2 = int(input("Please enter a integer:"))
int1 = int1 - 1
print(string[int1:int2])

#taks46
string2 = input("Please enter a string: ")
intt = int(input("Please enter a integer: "))
print(string2[:intt])

#task47
string3 = input("Please enter a string: ")
intt2 = int(input("Please enter a integer: "))
print(string3[intt2:])

#task48
user_input = input("Please enter string: ")
if user_input.find("a") >= 0:
    print("found")
else:
    print("not found")

#taks49
user_inputt = input("Please enter string: ")
item = input("Please enter search item: ")
if user_inputt.find(item) < 0:
    print("not found")
else:
    print("found")

#task50
user_inputt = input("Please enter string: ")
item = input("Please enter search item: ")
if user_inputt.find(item) < 0:
    print("not found")
else:
    print(f"found it at {user_inputt.find(item)}")

#task51
sentence = "The quick brown fox jumps over the lazy dog."
user_is_looking_for = input("What are you looking for? ")
if user_is_looking_for == "-1":
    print("Bye.")
elif sentence.find(user_is_looking_for) < 0:
    print("not found")
else:
    print(f"found it at {sentence.find(user_is_looking_for)}")

#task52
my_list = [1.2345, 2.3456, 3.4567, 4.5678]
new_list = []
newest_list = []
def to_two_decimal(listt):
    for num in listt:
        new_list.append(f"{num:.2f}")
    return new_list
to_two_decimal(my_list)
print(new_list)
def to_float(listing):
    for string in listing:
        newest_list.append(float(string))
    return newest_list
to_float(new_list)
print(newest_list)
