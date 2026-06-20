import random
#Welcome and greet the player
name=input('Enter your name: ')
print(f'\nWelcome to the Rock, Paper, Scissors game, {name}!')
print('You will be playing against a computer, first to get 3 points wins!')
print('\nThe rules of the game are simple: ')
print('Rock beats scissors, scissors beats paper, paper beats rock :D')
print("If you wanna quit the game, type 'quit' at any time!")

#The choices for the game
print('\nThe choices you can make are: ')
print('1. Rock')
print('2. Paper')
print('3. Scissors')
print(f'\nOKAII, GOODLUCK {name}!')

#computer's choice
def comp_choice():
    cchoice = random.randint(1,3)
    if cchoice==1:
        print('Computer chose Rock')
    elif cchoice==2:
        print('Computer chose Paper')
    elif cchoice==3:
        print('Computer chose Scissors')
    return cchoice
    
#game logic
upoints, cpoints = 0, 0
def logic(uchoice, cchoice):
    global upoints, cpoints
    if uchoice==cchoice:
        print('Its a tie!')
    elif (uchoice==1 and cchoice==3) or (uchoice==2 and cchoice==1) or (uchoice==3 and cchoice==2):
        print('You won this round!')
        upoints+=1
        if upoints==3:
            print(f'\nCONGRATS {name}, you have won the game!')
    else:
        print('Computer has won this Round!')
        cpoints+=1
        if cpoints==3:
            print('\nYou lost the game to a computer, better RNG next time :( ')
    
#validating user's choice
while True:
    try:
        uchoice =(input('\nEnter your choice (1-3): '))
        if uchoice=='quit':                             #if the user wants to quit the game
            print(f'\nThanks for playing, {name}!, See you later!')
            break
        uchoice=int(uchoice)
    except ValueError:
        print('\nWrong input!, Enter a number between 1 and 3')
        continue
    if uchoice>3 or uchoice<1:
        print('\nWrong input!, Enter a number between 1 and 3')
        continue
    choices={1: 'Rock', 2: 'Paper', 3: 'Scissors'}
    print(f'You chose {choices[uchoice]}')
    logic(uchoice, comp_choice())
    if upoints==3 or cpoints==3:
        print(f'Final Score: {name} - {upoints} points, computer - {cpoints} points')    
        break
    
