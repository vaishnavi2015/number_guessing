import random
def number_guessing():
   secret_number= random.randint(1,50)
   attempt = 5
   while attempt > 0:
      guess = int(input('enter a number between 1 and 50 - '))
      if guess < 1 or guess > 50:
         print('the guess is out of range, please enter the number again...')
         continue
      if guess == secret_number:
        print('wow u guessed the number. you won!')
        return
      attempt=attempt-1
      
      if attempt > 0:
         if guess < secret_number:
            print('entered number is smaller')
         else :
            print('entered number is bigger')
      if attempt == 0:
         print('your attempts are lapsed, bye !!!')

number_guessing()