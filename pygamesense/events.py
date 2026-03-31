class Event:
    def __init__(self, description, choices):
        self.description = description
        self.choices = choices

    def options(self):
        print(self.description)
        for key in self.choices:
            print("Option: " + str(key) + ": " + str(self.choices[key]["text"]))
            
        while True:
            choice = input("Choose: ")
            if choice in self.choices:
                return self.choices.get(choice)
                break
            else:
                print("Choice not found!")
                
        
        
