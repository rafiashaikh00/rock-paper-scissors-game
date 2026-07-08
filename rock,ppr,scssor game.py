"""import random
items_list=["Rock","Paper","Scissor"]


user_input=input("choose any ,ROCK Paper ,Scissor: ").capitalize()
if user_input not in items_list:
  print("invalid! kindly Enter Valid aruguments ") 
else:
    computer_choice=random.choice(items_list)
    print(F"{user_input}||{computer_choice}:")
   
    if user_input==computer_choice:
           print("Match is Tie!")
    elif user_input=="paper":
       if computer_choice=="Rock":
         print("Paper won")
       else:
         print("Scissor won")
    elif user_input=="Rock":
        if computer_choice=="Paper":
          print("Paper won")
        else:
           print("Rock won")
    elif user_input=="Scissor":
        if computer_choice=="Rock":
              
            print("Rock won")
        else:
             print("Scissor won")"""



import random
items_list=["Rock","Paper","Scissor"]
i=5
count=0
while count<=i:
     user_input=input("choose any ,ROCK Paper ,Scissor: ").capitalize()
     if user_input not in items_list:
         print("invalid! kindly Enter Valid aruguments ") 
     else:
         computer_choice=random.choice(items_list)
         print(F"{user_input}||{computer_choice}:")
   
     if user_input==computer_choice:
           print("Match is Tie!")
     elif user_input=="paper":
        if computer_choice=="Rock":
            print("Paper won")
        else:
            print("Scissor won")
     elif user_input=="Rock":
        if computer_choice=="Paper":
               print("Paper won")
        else:
               print("Rock won")
     elif user_input=="Scissor":
        if computer_choice=="Rock":
              
            print("Rock won")
        else:
            print("Scissor won")
     count=count+1

print("game over ")



