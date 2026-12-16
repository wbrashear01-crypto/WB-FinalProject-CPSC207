# Import statements: DO NOT delete these! DO NOT write code above this!
from random import randrange
from string import *

# -----------------------------------
# Helper code
# (you don't need to understand this helper code)
# Import hangman words

WORDLIST_FILENAME = "words.txt"

def load_words():
    """
    Returns a list of valid words. Words are strings of lowercase letters.
    
    Depending on the size of the word list, this function may
    take a while to finish.
    """
    print("Loading word list from file...")
    # inFile: file
    inFile = open(WORDLIST_FILENAME, 'r', 0)
    # line: string
    line = inFile.readline()
    # wordlist: list of strings
    wordlist = split(line)
    print("  ", len(wordlist), "words loaded.")
    print('Enter play_hangman() to play a game of hangman!')
    return wordlist

# actually load the dictionary of words and point to it with 
# the words_dict variable so that it can be accessed from anywhere
# in the program
words_dict = load_words()


# Run get_word() within your program to generate a random secret word
# by using a line like this within your program:
# secret_word = get_word()

def get_word():
    """
    Returns a random word from the word list
    """
    word=words_dict[randrange(0,len(words_dict))]
    return word

# end of helper code
# -----------------------------------


# CONSTANTS
MAX_GUESSES = 6

# GLOBAL VARIABLES 
secret_word = 'claptrap' 
letters_guessed = []

# From part 3b:
def word_guessed():
    '''
    Returns True if the player has successfully guessed the word,
    and False otherwise.
    '''
    global secret_word
    global letters_guessed

    result = True
    for letter in secret_word:
        if letter not in letters_guessed:
            result = False
    return result


def print_guessed():
    '''
    Prints out the characters you have guessed in the secret word so far
    '''
    global secret_word
    global letters_guessed
    character_list = []
    for letter in secret_word:
        if letter in letters_guessed:
            character_list.append(letter)
        else:
            character_list.append('-')


# my function with an extension
def print_guessed(secret_word,letters_guessed):
    character_list=[]
    for letter in secret_word:
        if letter in letters_guessed:
            character_list.append(letter)
        else:
            character_list.append('-')
# now im collecting the letters of the alphabet which have not been guessed
alphabet="abcdefghijklmnopqrstuvwxyz"
not_guessed_list=[]
for letter in alphabet:
    if letter not in letters_guessed:
        not_guessed_list.append(letter)
word_string=''.join(character_list)
not_guessed_string=' '.join(not_guessed_list)
return word_string+"\nLetters not guessed yet: "+not_guessed_string

def play_hangman():
    # Actually play the hangman game
    global secret_word
    global letters_guessed
    # Put the mistakes_made variable here, since you'll only use it in this function
    mistakes_made = 0
    letters_guessed = []   # starting each game with no guesses
       while True:
        print(MAX_GUESSES - mistakes_made, "guesses left")
        print(print_guessed())

        letter = input("Guess a letter: ")
        letter = letter.lower()

        if letter in letters_guessed:
            print("You already guessed that letter.")
        else:
            letters_guessed.append(letter)

            if letter in secret_word:
                print("Good guess!")
                if word_guessed():
                    print("You win! The word was", secret_word)
                    break
            else:
                print("Sorry, that letter is not in the word.")
                mistakes_made = mistakes_made + 1
                if mistakes_made == MAX_GUESSES:
                    print("You lose! The word was", secret_word)
                    break
    return None
