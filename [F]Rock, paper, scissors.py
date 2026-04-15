import random # done 14.04.26

play = input('Welcome to rock, paper, scissors. Would you like to play? (yes/no)')

if play == 'yes':
    print('May lord be on your side')
else:
    print('Boho, i dont care')

RPS = ('rock', 'paper', 'scissor')

while True:   
    player_x = input('Rock, paper, scissor? (writing something else, will result in a loss)')
    x = random.choice(RPS)

    if x == player_x:
        print('Its a tie!')

    elif (x == 'rock' and player_x == 'paper') or (x == 'scissor' and player_x == 'rock') or (x == 'paper' and player_x == 'scissor'):
        print('You win! Congratulations')

    else:
        print('You lost')

    slutt = input('Would you like to try again? ')
    if slutt == 'no':
        break
    else:
        print('I will pray for you this time!')

print('Thank you for playing')
        

    

    



