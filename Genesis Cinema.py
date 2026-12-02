# prompt = f"\nHello Welcome to Genesis Ciniema"
# prompt += f"\nWe'll be showing 'Infinite' today"
# prompt += f"\nAre you here alone or with company: "

# ans1 = ("Enter your age(s) to know the cost of your movie ticket: ")
# ans2 = ("What is the number of your companions: ")


# data = input(prompt)
# if data == "alone" or "Alone":
#       message = int(input(ans1))
# elif data == "company"or"with company"or"Company":
#     info = int(input(ans2))

#     if info <= 9:
#         message = int(input(ans1))
#     elif info > 9:
#         print("Sorry but we do not have seats available for that number!")
        
#     else:
#         print("Please enter the number of your companions")
# else:
#     print("Please choose a vaild option!")
    
    

# #perform another check

# if message < 3:
#         print("Congratulations young one your ticket is free")
# elif message < 12:
#         print("Your ticket costs only $10")
# elif message < 18:
#         print("Your ticket costs only $15")
# elif message < 30:
#         print("Your ticket costs only $20")
# elif message < 85:
#         print("Your ticket costs only $25")
# elif message <= 101:
#         print("Your ticket costs only $10")
# elif message > 101:
#         print("Please enter a valid age")
# else:
#         print("Kindly enter a valid number")


def ticketgen(mess):
        if mess < 3:
                print("Congratulations young one your ticket is free")
        elif mess < 12:
                print("Your ticket costs only $10")
        elif mess < 18:
                print("Your ticket costs only $15")
        elif mess < 30:
                print("Your ticket costs only $20")
        elif mess < 85:
                print("Your ticket costs only $25")
        elif mess <= 101:
                print("Your ticket costs only $10")
        elif mess > 101:
                print("Please enter a valid age")
        else:
                print("Kindly enter a valid number")

man = ticketgen(30)
print(man)
        