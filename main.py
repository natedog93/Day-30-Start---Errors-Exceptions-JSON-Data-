#FileNotFound Error
# with open("a_file.txt") as file:
#     file.read()
try: #think of it as an if statement - If something fails, do xxx
    file = open("a_file.txt")
    a_dictionary = {"Key": "Value"}
    print(a_dictionary["keyerror"])
except FileNotFoundError: #Creating file from scratch
    file = open("a_file.txt", "w") #looks for file in w mode, if not found, creates one
    file.write("Anything you want within the except block")
except KeyError as error_message: #Essentially assigning a variable for the value of your KeyError to be used
    print(f"The key {error_message} does not exist")
else: #If all the above succeeds, do the following
    content = file.read()
    print(content)
finally:
    file.close()
    print("File was closed")

#KeyError
# a_dictionary = {"key": "value"}
# value = a_dictionary["non_existent_key"]

#IndexError
# fruit_list = ["Apple", "Bannaa", "Pear"]
# fruit = fruit_list[5]

#TypeError
# text = "abc"
# print(text + 5)

#Catching Exceptions
    #try: Something that might cause an exception
    #except: Do this if there WAS an exception
    #else: Do this if there were NO exceptions
    #finally: Do this no matter what happens
