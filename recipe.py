class Recipe :
    def __init__ (self,name,ingredients,cooking_time,instructions):
        self.name = name
        self.instructions= instructions
        self.cooking_time = cooking_time
        self.ingredients = ingredients
 
        
        
    def display_recipe(self)  :
       print(f"Name : {self.name}") 
       print(f"instructions: {self.instructions}")
       print(f"Ingredients :{ self.ingredients}")
       print(f"cooking_time :{self.cooking_time}")
       print("_" * 20 )


def Create_recipe () :
    name = input("Enter recipe name : ")
    ingredients = input("Enter ingredients (comma-spearate) : ")
    cooking_time = input("Enter cooking time:")
    instructions= input("Enter instructions: " )
    return Recipe(name,ingredients,cooking_time,instructions)
print("welcome to Recipe collection \n ")

my_recipe = Create_recipe ()

print("Recipe added successfully  " ) 
print("Displaying Recipe..." )

my_recipe.display_recipe()



    
    


