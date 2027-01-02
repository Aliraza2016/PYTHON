class student:
    #static feature
    grade = 6
    name = "Ali Raza"

    def introduction(self): ##method 1 
        print("Hi I am a student")

    def details(self): #method
        print("My name is", self.name)
        print("I study in grade", self.grade)

Ali = student() #create new object
Ali.introduction()
Ali.details()
print(Ali.name)