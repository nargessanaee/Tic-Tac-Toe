def clear_output():
    print("\033[H\033[J", end="")

def display_bord (bord):
    clear_output()
    print(' '+bord[1]+" | "+bord[2]+" | "+bord[3])
    print("---+---+---")
    print(' '+bord[4]+" | "+bord[5]+" | "+bord[6])
    print("---+---+---")
    print(' '+bord[7]+" | "+bord[8]+" | "+bord[9])


def player_input():
    marker = ''
    while marker not in ['x','o']:
        marker = input("player1, Please enter either 'x' or 'o': ")

    player1 = marker
    player2 = ''
    if player1 == 'x':
        player2 = 'o'
    else :
        player2 = 'x'
    return player1, player2

def place_marker(bord, marker, position):
    bord[position] = marker

def win_check(bord, mark):
    return (
        # حالت های افقی
            (bord[1] == bord[2] == bord[3] == mark) or
            (bord[4] == bord[5] == bord[6] == mark) or
            (bord[7] == bord[8] == bord[9] == mark) or
        # حالت های مورب
            (bord[1] == bord[5] == bord[9] == mark) or
            (bord[3] == bord[5] == bord[7] == mark) or
        # حالت های عمودی
            (bord[1] == bord[4] == bord[7] == mark) or
            (bord[2] == bord[5] == bord[8] == mark) or
            (bord[3] == bord[6] == bord[9] == mark))
import random
def chose_first():
    flip = random.randint(0,1)
    if flip == 0:
        return 'player1'
    else:
        return 'player2'

def space_check(bord, position):
    return bord[position] == ' '

def full_bord_check(bord):
    for i in range(1,10):
        if space_check(bord, i):
            return False
    return True

def player_chose(bord):
    position = 0
    while position not in [1,2,3,4,5,6,7,8,9] or not space_check(bord,position):
        position = int(input("Please enter your position choice (1,2,3,4,5,6,7,8,9): "))
    return position

def replay():
    choice = input("play again? (y/n): ")
    return choice == 'y'




# game:

print("welcome to tic tac toe game")

while True:

    the_bord = [" "]*10

    player1_marker, player2_marker = player_input()

    turn = chose_first()
    print(turn , 'play first')

    play_game = ''
    while play_game != 'y' and play_game != 'n':
        play_game = input(" are you ready? (y/n): ")

        if play_game == 'y':
            game_on = True
        else:
            game_on = False

    # start game

    while game_on:
        if turn == 'player1':
            print('player 1:')
            display_bord(the_bord)
            position = player_chose(the_bord)
            place_marker(the_bord, player1_marker, position)

            if win_check(the_bord, player1_marker):

                display_bord(the_bord)
                print('player 1 wins!')

                game_on = False
            else:
                if full_bord_check(the_bord):
                    display_bord(the_bord)
                    print('game over!')
                    break
                else:
                    turn = 'player2'



        else:
            print('player 2:')
            display_bord(the_bord)
            position = player_chose(the_bord)
            place_marker(the_bord, player2_marker, position)

            if win_check(the_bord, player2_marker):

                display_bord(the_bord)
                print('player 2 wins!')

                game_on = False
            else:
                if full_bord_check(the_bord):
                    display_bord(the_bord)
                    print('game over!')
                    break
                else:
                    turn = 'player1'



    if not replay():
        break

