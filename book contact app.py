import emoji
from colorama import Fore

tel = emoji.emojize(":telephone:")

print(Fore.YELLOW)

print(tel*14+" "+"BOOK CONTACT APP"+" "+tel*14)
print("press 1 for add new contact:\n"
     "press 2 for delete the contact:\n"
     "press 3 for update contact:\n"
     "press 4 for check the contact:\n"
     "press 5 for count contact:\n"
     "press 6 for exit from contact book app:")
print(tel*34)
print(Fore.WHITE)

contact_list = {}

while True:

  try:

      press = int(input( Fore.WHITE + "\nChoose an option: 1.Add, 2.Delete, 3.update, 4.check, 5.count, 6.exit:"))
      if press == 1:

          name = input("Enter the name to add in contact book = ")

          if name in contact_list:
              print(f"{name} is already in your contact book")

          else:
              name = input("Enter the name = ")
              contact = int(input("Enter contact number = "))
              address = input("Enter user address = ")
              contact_list[name] = {"contact": contact, "address": address}
              print(f"{name} has been added into the contact book")


      if press == 2:
          name = input("Enter the name to delete = ")
          if name in contact_list:
              contact_list.pop(name)
              print(f"\n{name} has been removed from your contact book")

          else:
              print(f"{name} is not in your contact book")


      if press == 3:

          name = input("Enter the name to update = ")

          if name in contact_list:
              number = int(input("Enter your number="))
              address = input("Enter your address=")
              contact_list[name] = {"number": number, "address": address}
              print(f"{name} contact's has been updated into your contact book")


          else:
              print("This contact is not in your contact list")
              add_contact = input("do you  want to add this contact in your contact_list, (Yes|No)=")

              if add_contact == "yes":

                  name = input("enter the name=")
                  contact = int(input("enter contact number="))
                  address = input("enter user address=")
                  contact_list[name] = {"contact": contact, "address": address}
                  print("you have updated your contact")

              else:
                  print("okey")

      if press == 4:
          name = input("check your contact in your contact_list=")
          if name in contact_list:
              print(contact_list[name])
          else:
              print(f"{name} is not in your contact list")
              user = input("do you want to add this contact in your contact_list=")
              if user == "yes":
                  print("please give your contact's details to add in contact book")
                  name = input("Enter the name=")
                  contact = int(input("Enter contact number="))
                  address = input("Enter user address=")
                  contact_list[name] = {"contact": contact, "address": address}
                  print(f"{name} has been added into your contact list")
              else:
                  print("Okey")

      if press == 5:
          total_contact = len(contact_list)
          print(f"this is contact: {total_contact}")

      if press == 6:
          user = input("do you want to exit from book contact app=")
          if user == "yes":
              print("you have exited")
              break

  except ValueError:
      print(Fore.RED + "Invalid Input! (Integer value is acceptable only)")


