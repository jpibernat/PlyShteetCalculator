#####################
###Welcome message###
#####################
print("Welcome to the plywood sheet calculator!\n----------------------------------------\n")
print("In order to calculate how many sheets of ply you will need for your project, I will ask you to input some data")
print("\n-----------------------------------------------------\n>>> PLEASE TYPE ALL DIMENSIONS IN MILIMETERS (MM) <<<\n-----------------------------------------------------\n")

###################################
###Variables for collecting data###
###################################
sidePanels = int(input("How many side panels?\n -> "))
if(int(sidePanels)) >= 1:
  sidePanelWidth = int(input("Type the width of your side panel (individual)\n -> "))
  sidePanelLenght = int(input("Type the lenght of your side panel (individual)\n -> "))
elif sidePanels == 0:
  sidePanelWidth = 0
  sidePanelLenght = 0
  
frontPanels = int(input("How many front panels?\n -> "))
if (int(frontPanels)) >= 1:
  frontPanelWidth = int(input("Type the width of your front panel (individual)\n -> "))
  frontPanelLength = int(input("Type the length of your front panel (individual)\n -> "))
elif frontPanels == 0:
  frontPanelWidth = 0
  frontPanelLength = 0

backPanels = int(input("How many back panels?\n -> "))
if (int(backPanels)) >=1:
  backPanelWidth = int(input("Type the width of your back panel (individual)\n -> "))
  backPanelLenght = int(input("Type the lenght of your back panel (individual)\n -> "))
elif backPanels == 0:
  backPanelWidth = 0
  backPanelLenght = 0

topPanels = int(input("How many top panels?\n -> "))
if (int(topPanels)) >=1:
  topPanelWidth = int(input("Type the width of your top panel (individual)\n -> "))
  topPanelLenght = int(input("Type the length of your top panel (individual)\n -> "))
elif topPanels == 0:
  topPanelWidth = 0
  topPanelLenght = 0
  
bottomPanels = int(input("How many bottom panels?\n -> "))
if (int(bottomPanels)) >=1:
  bottomPanelWidth = int(input("Type the width of your bottom panel (individual)\n -> "))
  bottomPanelLenght = int(input("Type the lenght of your bottom panel (individual)\n -> "))
elif bottomPanels == 0:
  bottomPanelWidth = 0
  bottomPanelLenght = 0

drawers = input("Do you want to calculate drawer faces?\n 'Y / N' -> ")
if drawers == "Y" or drawers == "y":
  drawerFaces = int(input("How many drawer faces?\n -> "))
  drawerWidth = int(input("Type the width of a drawer face (individual)\n -> "))
  drawerLength = int(input("Type the length of a drawer face (individual)\n -> "))
elif drawers == "N" or drawers == "n":
  drawerFaces = 0
  drawerWidth = 0
  drawerLength = 0

###############################
###STANDARD PANEL DIMENSIONS###
###############################
panel = int(2400 * 1200)

#################################################
###CALCULATE TOTAL DIMENSIONS PROVIDED BY USER###
#################################################
total = (sidePanelWidth * sidePanelLenght) * sidePanels + (frontPanelWidth * frontPanelLength) * frontPanels + (backPanelWidth * backPanelLenght) * backPanels + (topPanelWidth * topPanelLenght) * topPanels + (bottomPanelWidth * bottomPanelLenght) * bottomPanels + (drawerWidth * drawerLength) * drawerFaces

result = round(total / panel, 2)

##########################
###CONFIRMATION MESSAGE###
##########################
print(f"\nThank you for using this program!\n\nTo build your proyect you will need {result} sheets of plywood.\n\n***Please note that this calculator contemplates a standard sheet of 2400mm by 1200mm***")
