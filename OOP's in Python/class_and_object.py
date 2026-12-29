# OOP's Basics in Python

class Avengers:

    def __init__(self,name,power,wepon,nationality):
        self.name = name 
        self.power = power
        self.wepon = wepon 
        self.nationality = nationality

    def introduction(self):
        print(f"Hello my name is {self.name }")
    
    def Having_power_and_wepon(self): 
        print (f"I have {self.power} power and i carrying {self.wepon} as my wepon")

    def nationality_of_avenger(self):
        print(f"My nationality is {self.nationality}")

    def login_status(self):
        if self.name == "Iron Man":
            print(f"{self.name} is logged in") 
        else:
            print(f"{self.name} is not allowed to login") 

Login=Avengers(input("Enter your name: "),"High","Suit","American")
print(Login.introduction(),Login.Having_power_and_wepon(),Login.nationality_of_avenger(),Login.login_status())


# class colours_sheet:

#     def __init__(self,colour_name,colour_code,colour_type,colour_shade):
#         self.colour_name = colour_name
#         self.colour_code = colour_code
#         self.colour_type = colour_type
#         self.colour_shade = colour_shade

#     def colour_details(self):
#         print(f"Colour Name: {self.colour_name}")
#         print(f"Colour Code: {self.colour_code}")
#         print(f"Colour Type: {self.colour_type}")
#         print(f"Colour Shade: {self.colour_shade}") 

# colour1 = colours_sheet("Red","#FF0000","Primary","Dark")
# colour2 = colours_sheet("Blue","#0000FF","Primary","Light")

# print(colour1.colour_details())
# print(colours_sheet.colour_details(colour1)) #both methode are same bu here we can call the method by class name and pass the object as argument
    