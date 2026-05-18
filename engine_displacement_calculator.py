calculations = 1 #set calculations for the first calculation on 1
while True:
 print("---------------------------------------")
 print("ENGINE DISPLACEMENT CALCULATOR")
 print("---------------------------------------")
 print()
 print("Calculation ", calculations)  #shows the number of your calculation
 s = input("Click + press enter to start, or type: formula, break, help ")#options
 print()#only design
 print()
 if s.strip().lower() == "break":#if the user wants to break the program
   break
 if s.strip().lower() == "formula":#if the user wants to know the formula
   print("Formula to calculate the engine displacement: pi/4 * Bore^2 * stroke * number_of_cilynders")#shows the formula
   print()#only design
   print()
   continue #the program is going to show the home menu
 if s.strip().lower() == "help":#if somebody wants to see the help menu
   print("HELP MENU")
   print("------------------------------------------------------------------------------")#only desing
   print("This is a program made with python to calculate the engine displacement.")
   print()
   print("Notes for using:")
   print("-Type . (A point) Instead of , (decimal) for ex. 7.5")
   print("-Only use cm and mm as a unit for bore and")
   print(" stroke and only type in the short version (cm, mm)")
   print("-Type bore and stricke in without unit")
   print()
   print("Please write in the comments with I could do better (also the introductions).")#also if you can see something in here
   print()
   print("Tanks for using my program.")
   print("------------------------------------------------------------------------------")#only desing
   print()
   print()
   continue#the programm is going to show the home menu

 
 print()#only design
 print()

 #get informations
 u = input("Unit of Bore AND Stroke (both in the same unit) ").strip().lower()#unit of bore and stroke
 if u not in ("cm", "mm"):
   print("Invalid unity. Pls try again with cm or mm")
   print()
   continue
    

 while True:#if you type in something wrong the question will repeat
  try:
    b = float(input("BORE of cylinders without unit "))#bore of the cylinder
    break
  except ValueError:
     print("Invalid input. Input has to be a number. pls try again")#a error note if the input is Invalid
  
 
 while True:#if you type in something wrong the question will repeat
    try:
     s = float(input("STROKE of cylinders without unit "))#stroke of the cylinder
     break
    except ValueError:
     print("Invalid input. Input has to be a number. pls try again")#a error note if the input is Invalid
    
 
 while True:#if you type in something wrong the question will repeat
    try:
     nc = int(input("NUMBER OF CYLINDERS in the engine "))#number of cylinders in the engine
     break
    except ValueError:
      print("Invalid input. Input has to be a number. pls try again")#a error note if the input is Invalid
   
 
 print()#only design
 print()

 #calculation
 ed = 3.1415926535/4 * (b**2) * s * nc

 print("------------------------------------------------------------------------------")#only desing
  #convert in the unit from u 
 if u.strip().lower() == "cm": #other possibilities how people could write the unit (pls do not try this)
    print("Engine displacement in cm^3: ", round(ed, 3)) #show it in cm^3
    print("Engine displacement in L: ", round(ed/1000, 3)) #convert it in L
 else: #other possibilities how people could write the unit (pls do not try this)
    print("Engine displacement in cm^3: ", round(ed/1000, 3))#convert it in cm^3
    print("Engine displacement in L: ", round(ed/1000000, 3))#convert it in L

 print("------------------------------------------------------------------------------")#only design
 print()
 print("If the calculation is not right, check your input and try again")#note if your calculation should be wrong
 calculations +=1 #increase calculations increases invoices by 1 (for the next calculation)
 o = input("Click and press enter for the next calculation or type break to end the program ")#possibility to start the calculation or end the program
 if o.strip().lower() == "break":
    break
 print()#only design
 print()
 print()