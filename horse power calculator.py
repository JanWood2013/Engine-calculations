while True: #start of the endless loop
 print()#only design
 print()
 print("--------------------------------------------")#only design
 print("HORSE POWER CALCULATOR - by JanWood2013")#title
 print("--------------------------------------------")#only design
 o = input("Press ENTER to start or type HELP to know what you can do (no space between the letters) ").strip().lower() #asks the option
 print()#only design

 if o == "break":#if o == break the program will stop
     break
 elif o == "formula":
  print("Horse power")
  print("(RPM * t)/5,252")#shows the formula for hp
  print("-RPM: maximum revolutions per minute")#explains
  print("-t: Torque")
  print()#only design 
  print("RPM (revolutions Per Minute)")
  print("(HP * 5,252)/t")#shows the formula for rpm
  print("-HP: Horse power")#explains
  print("-t: Torque")
  print()#only design
  print("Torque")
  print("(HP * 5,252)/RPM")#shows the formula for 
  print("-HP: Horse power")
  print("-RPM: revolutions Per Minute")
  print()#only design

 elif o == "help":#explains what you can do here
    print("Commands:(command:explanation)")
    print("-Calculate: Only press enter in the home menu")#
    print("-Formula: Shows the formula and explains it")#
    print("-Break: Stops the program")#
    print("-OV: Calculate other worth")#
    print()
    print("Notes for using")
    print("unit of HP (Horse power) -> hp (horse power)")
    print("Unit of RPM (revolutions Per Minute) -> rpm (revolutions per Minute)")
    print("Unit of Torque -> lb*ft (pound * feet)")
    continue

 elif o == "ov":#if the user wants to calculate an other value
    w = input("RPM or torque? ").strip().lower()#asks

    if w == "rpm":#if the user wants to calculate rpm
       while True:
          try:
             hp = float(input("type in horse power "))#asks horse power
             break
          except ValueError:
             print("Invalid input. Please type in a number")#error note if the input is wrong
             print()#only design

       while True:  
          try:
            t = float(input("Type in the torque of your engine "))#asks torque
            break
          except ValueError:
            print("Invalid input. Please type in a number")#error note if the input is wrong
            print()#nly design

       rpm = (hp * 5.252)/t#calculates
       print("revolutions per minute of your engine:", round(rpm*1000,2))#shows result // *1000 because the result is right, but 1000 times too small
       print()

    elif w == "torque":
       
      while True:
        try:
          hp = float(input("Type in horse power "))
          break
        except ValueError:
          print("Invalid input. Please type in a number")
          print()#only design
        
      while True:
          try:
            rpm = float(input("Type in the revolutions per minute "))
            break
          except ValueError:
            print("Invalid input. Please type in a number")
            print()#only desin

      t = (hp * 5.252)/rpm #calculate 
      print("The torque of your engine: ", round(t*1000,2))#shows the result // *1000 because the result is right, but 1000 times too small
      print()#only design

 else: #when if isnt true the program will start
    while True:
     try:
        rpm = float(input("Type in the revolutions per minute of your engine "))#asks abut the rotations per minute 
        break
     except ValueError:#if the input is wrong
        print("Invalid input. Please type in a number")#error note if input is wrong
     print()#only design

    while True:#if you type in something wrong the question will repeat
        try:
           t = float(input("Type in the torque of your engine "))#asks about the torque
           break
        except ValueError:#if the input is wrong
           print("Invalid input. Please type in a number")#error note if input is wrong
           print()#only design 
           print()

    hp = (rpm * t)/5.252#calculates the horse power 
    print("The horse power of your engine amounts to ", round(hp,2), "----------result")#shows the result
    print()#only design
 o2 = input("Press enter to start or break to stop the program ").strip().lower()#asks the second option
    
 if o2 == "break":
    break
 print("Thank you for using! Hopefully see you again!")