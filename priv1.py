class myclass:
    
    
    __privateVar=27
    
    def __privateMeth(self):
        print(" i am in class my class")

    def hello(self):
        print("private variable value:",myclass.__privateVar)
foo=myclass()
foo.hello()
foo. __privateMeth()
