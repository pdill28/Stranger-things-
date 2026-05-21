

if __name__ == '__main__':
    print('welcome to peyton\'s stranger things trivia game!')

    score = 0 
#start of the game
    response = input('what is the name of the town where stranger things takes place? ')
    if response.lower() == 'hawkins':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is hawkins.')

    response = input('what is the name of the parallel universe in stranger things? ')
    if response.lower() == 'the upside down' or response.lower() == 'upside down':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is the upside down.') 
 #continue with the rest of the questions
    response = input('what is the name of the game that the kids play in season 1? ')
    if response.lower()== 'dungeons and dragons ' or response.lower() == 'd&d':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is dungeons and dragons or d&d.')

    response = input('how many people die in stranger things season 3? ')
    if response == '3':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is 3.')

    response = input('what is the name of the  actor who plays eleven? ')
    if response.lower() == 'millie bobby brown':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is millie bobby brown.')

    response = input('what is the name of the villain in season 4 and 5? ')
    if response.lower() == 'vecna':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is vecna.')

    response = input ( 'what is the name of the actor who plays mike? ')
    if response.lower() == 'finn wolfhard':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is finn wolfhard.')
#question 8
    response = input ( 'what  is the color of the van that the kids use to escape from the upside down? ')
    if response == 'red':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is red.')
 
    response = input('what is the name of the actor who plays will? ')
    if response.lower() == 'noah schnapp':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is noah schnapp.')

    response = input('Which character was the first to be targeted by Vecna in Season 4? ')
    if response.lower() == 'Chrissy':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is chrissy .')

    response = input('what is the name of the actor who plays dustin? ')  
    if response.lower() == 'gaten matarazzo':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is gaten matarazzo.')

    response = input('what is the name of max favorite song that save her from vecna? ') 
    if response.lower() == 'running up that hill':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is running up that hill.')

    response = input('what is eleven real name?')  
    if response.lower() == 'jane hopper ' or response.lower() == 'jane':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is jane hopper or jane.')

    response = input('how dose will comunicate with his mom in season 1?')
    if response.lower() == 'lights':
        print('correct!')
        score += 1
    else:
        print('incorrect! the correct answer is lights.')
#game over
    print('your final score is ' + str(score) + ' out of 15.')
    
 

    

    