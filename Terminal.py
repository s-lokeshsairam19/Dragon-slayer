#characters
Player = 80
Ice_dragon = 150
Fire_dragon  = 130
Lightning_dragon = 110
Magic = 2
A = "A"
Pot = 2

import random

Dps = random.randint(5,30)#Sword damage
Ips = random.randint(15,30)#ice dragon damage
Fps = random.randint(18,36)#fire dragon damage
Lps = random.randint(20,40)#Lightning dragon damage
Mps = random.randint(30,40)#Magic damage
HP = random.randint(40,60)#Healing potion

print("Dragon slayer🐲\n") # home screen

#starting game
start = input('Press A to start: ') 
while start != A:
  start = input('Press A to start: ')

if start == "A":
 print("\nchoose direction:\n 1)Left\n 2)Middle\n 3)Right\n")
#Left direction(ice dragon)
D = int(input("(1-3): "))
if D == 1:
  print("\nA cold breeze touches you 🌬️\n Do you wish to Continue")
  I = int(input(' 1)Yes\n 2)No\n (1-2):'))
  while I != 1:          #Loop for direction 
     print("\nA wall of ice has blocked the exit")  
     I = int(input('press 1 to continue:'))  

  if I == 1:            #ice dragon fight sequence
      print("\nYou have encountered the frost Dragon domain 🐉❄️")  

  while Ice_dragon > 0 and Player > 0:
    print(f"\nPlayer HP: {Player}")
    print(f"Ice Dragon HP: {Ice_dragon}")
    print(f"Magic left: {Magic}")

    M = int(input("\n Select option:\n 1)Fight ⚔️\n 2)Heal ❤️\n (1-2): "))
    
    # fighting option
    if M == 1:
     Y = int(input("\nSelect option:\n 1)Sword 🗡️\n 2)Magic ✨\n (1-2): "))

     if Y == 1:
      Ice_dragon -= Dps
      print("\nyou hit it with your Sword! Ice dragon hp:", Ice_dragon)

     elif Y == 2 and Magic > 0:
      Ice_dragon -= Mps
      Magic -= 1
      print("\nIce dragon took magic damage, Ice dragon hp:", Ice_dragon)
      print("\nyou have spells left", Magic)

     elif Y == 2 and Magic <= 0:
       print('\nYou have no magic left')

     else:
        Y = int(input("\n 1)Sword\n 2)Magic\n (1-2): "))

    elif M == 2 and Pot > 0: #healing
     Player += HP
     Pot -= 1
     print("\nyou have healed yourself, Player hp:", Player)
     print("\nyou have potion left", Pot)
    elif M == 2 and Pot <= 0:
      print('\nYou have no potions left')

    # dragon attack
    if Ice_dragon > 0:
     Player -= Ips
     print("\nIce dragon has attacked you! Player HP:", Player) 

    else:
     M = int(input("\n Select option:\n 1)Fight ⚔️\n 2)Heal ❤️\n (1-2): "))
  
if Ice_dragon <= 0:
 print('\nYou killed the frost dragon and became the ruler of frost land 🗻👑')
 exit_input = input("Press A to exit: ")
 while exit_input != "A":
     exit_input = input("Press A to exit: ")

elif Player <= 0:
 print('\nYou died ☠️')
 exit_input = input("Press A to exit: ")
 while exit_input != "A":
     exit_input = input("Press A to exit: ")

#Right direction(fire dragon)
elif D == 3:
    print("\nA hot steam touches you 🔥\n Do you wish to Continue")
    F = int(input(' 1)Yes\n 2)No\n (1-2): '))
    
    while F != 1:          #Loop for direction
      print("A Flame wall has blocked the exit")
      F = int(input('press 1 to continue: ')) 
    
    if F == 1:              
     print("\nYou have entered the fire Dragon domain 🐉🔥") #fire dragon fight sequence
     while Fire_dragon > 0 and Player > 0:
      print(f"\nPlayer HP: {Player}")
      print(f"Fire Dragon HP: {Fire_dragon}")
      print(f"Magic left: {Magic}")

      M = int(input("\n Select option:\n 1)Fight ⚔️\n 2)Heal ❤️\n (1-2): "))
      
      # fighting option
      if M == 1:
       Y = int(input("\nSelect option:\n 1)Sword 🗡️\n 2)Magic ✨\n (1-2): "))

       if Y == 1:
        Fire_dragon -= Dps
        print("\nyou hit it with your Sword!, Fire dragon hp:", Fire_dragon)

       elif Y == 2 and Magic > 0:
        Fire_dragon -= Mps
        Magic -= 1
        print("\nFire dragon took magic damage, Fire dragon hp:", Fire_dragon)
        print("\nyou have spells left", Magic)

       elif Y == 2 and Magic <= 0:
         print('\nYou have no magic left')

       else:
        Y = int(input("\nSelect option:\n 1)Sword 🗡️\n 2)Magic ✨\n (1-2): "))

      elif M == 2 and Pot > 0: #healing
       Player += HP
       Pot -= 1
       print("\nyou have healed yourself", Player)
       print("\nyou have potion left", Pot)
      elif M == 2 and Pot <= 0:
        print('\nYou have no potions left')

      # dragon attack
      if Fire_dragon > 0:
       Player -= Fps
       print("\nFire dragon has attacked you! Player HP:", Player)
    else:
     print("\nchoose direction:\n 1)Left\n 2)Middle\n 3)Right\n")
     D = int(input('(1-3): '))
   
if Fire_dragon <= 0:
 print('\nYou killed the fire dragon and became the ruler of Molten land 🌋👑')
 exit_input = input("Press A to exit: ")
 while exit_input != "A":
     exit_input = input("Press A to exit: ")

elif Player <= 0:
 print('\nYou died ☠️')
 exit_input = input("Press A to exit: ")
 while exit_input != "A":
     exit_input = input("Press A to exit: ")

#MIDDLE direction(lightning dragon)
elif D == 2:
    print("\nA electric shock touches you ⚡\n Do you wish to Continue")
    L = int(input(' 1)Yes\n 2)No\n (1-2): '))
    
    while L != 1:          #Loop for direction
      print("\nA electric barrier has blocked the exit")   
      L = int(input('press 1 to continue: '))

    if L == 1:
     print("\nYou have entered the lightning Dragon domain 🐉⚡") #lightning dragon fight sequence    
     while Lightning_dragon > 0 and Player > 0:
      print(f"\nPlayer HP: {Player}")
      print(f"Lightning Dragon HP: {Lightning_dragon}")
      print(f"Magic left: {Magic}")

      M = int(input("\n Select option:\n 1)Fight ⚔️\n 2)Heal ❤️\n (1-2): "))
      # fighting option
      if M == 1:
       Y = int(input("\nSelect option:\n 1)Sword 🗡️\n 2)Magic ✨\n (1-2): "))

       if Y == 1:
        Lightning_dragon -= Dps
        print("\nyou hit it with your Sword!, Lightning dragon hp:", Lightning_dragon)
      
       elif Y == 2 and Magic > 0:
        Lightning_dragon -= Mps
        Magic -= 1
        print("\nLightning dragon took magic damage, Lightning dragon hp:", Lightning_dragon)
        print("\nyou have spells left", Magic)
      
       elif Y == 2 and Magic <= 0:
        print('\nYou have no magic left')
      
       else:
        Y = int(input("\n 1)Sword 🗡️\n 2)Magic ✨\n (1-2): "))

      elif M == 2 and Pot > 0: #healing
       Player += HP
       Pot -= 1
       print("\nyou have healed yourself", Player)
       print("\nyou have potion left", Pot)
       
      elif M == 2 and Pot <= 0:
        print('\nYou have no potions left')

      # dragon attack
      if Lightning_dragon > 0:
       Player -= Lps
       print("\nLightning dragon has attacked you! Player HP:", Player)

if Lightning_dragon <= 0:
 print('\nYou killed the lightning dragon and became the ruler of Electro land 🌩️👑')
 exit_input = input("Press A to exit: ")
 while exit_input != "A":
    exit_input = input("Press A to exit: ")

elif Player <= 0:
 print('\nYou died ☠️')
 exit_input = input("Press A to exit: ")
 while exit_input != "A":
    exit_input = input("Press A to exit: ")