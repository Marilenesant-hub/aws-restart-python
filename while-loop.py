# AWS re/Start - Exercício de Loop While
import random

# Exibição das regras do jogo
print("Welcome to Guess the Number!")
print("The rules are simple. I will think of a number, and you will try to guess it.")

# Gerando um número aleatório entre 1 e 10
number = random.randint(1,10)

# Variável para verificar se o usuário adivinhou
isGuessRight = False

# Lógica do jogo usando o loop while
while isGuessRight != True:
    guess = input("Guess a number between 1 and 10: ")
    if int(guess) == number:
        print("You guessed {}. That is correct! You win!".format(guess))
        isGuessRight = True
    else:
        print("You guessed {}. Sorry, that isn’t it. Try again.".format(guess))
