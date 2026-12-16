# CPSC-207-Hangman-Project
Through a guided activity, you'll build a playable hangman game.  This project is adapted from MIT OpenCourseWare 6.189. 

The following provides a step-by-step approach to help you build the game.  

# Problem 1
In class we built a function find the maximum value of a list.  It went something like this.

```
def maxval(some_list):
  max_val= None
  for val in some_list:
    if val > max_val:
      max_val = val
  return max_val
```


Modify this function to write a function, for_for_all, which loops through a list to determine if all elements in the list are less than 6.  Check your code using some_list=[1,5,3,4] and some_list=[5,3,7,5] in addition to some examples you create.  Then, modify that function to write a function, for_for_some, which will return True if at least one element in a list is less than 6.  Test on [7,8,7,9] and [7,2,5,8].  Hint: the first is equivalent to checking A and B and C and D and... and the second is equivalent to checking A or B or C or D or...

# Note I changed the code when I put the code....
# Problem 1 
# making for_for_all function
def for_for_all(some_list):
    result=True
    for val in some_list:
        if val>=6:
            result=False
    return result

# these are tests I'm conducting on my code
print(for_for_all([1,5,3,4]))
# We know this would be true when you run the code
# now conducting our second test
print(for_for_all([5,3,7,5]))
# we know this would return/print False since 7 is not less than 6

# now to test my own examples
print(for_for_all([7]))
# the above code would print False
print(for_for_all([9,9,9]))
# the above code would print True
print(for_for_all([]))
# we know the above code would print True when ran

# Now to create the for_for_some function
def for_for_some(some_list):
    result=False
    for val in some_list:
        if val<6:
            result=True
    return result

# now to try the given tests
print(for_for_some([7,8,7,9]))
# we know the above code would print False, we know 6 isn't less than 6
print(for_for_some([1]))
# when ran, the above function would print True
print(for_for_some([]))
# the above code would print False since the list is empty

# Problem 2
We're going to start by storing the state of the game in variables at the top of the function play_hangman.  The state is a complete description of all of the information about the name.  For hangman, we need to store 3 pieces of information:

secret_word: the word they are trying to guess (string)
letters_guessed: the letters that they have guessed to so far (list)
mistakes_made: the number of incorrect guessed they've made so far (int)

For now, set secret_word to be "claptrap".  Once we've finished out program and got it working, then we'll change the secret_word to be get_word(), a function that pulls a random word from the file words.txt.  This function is already defined for you.  (This is called incremental programming-instead of trying to get everything right the first time, we'll get the basic program working then incrementally add small portions of the code.)  "claptrap" was selected because it's reasonably long and has duplicate letters.  Hopefully that will allow us to catch any bugs we might make.

Question: why can't we used len(letters_guessed) for mistakes_make?

Note the constant variable underneath the helper code sets MAX_GUESSES=6.  Constant just means that we won't change it.  This isn't enforced so be careful not to accidentally change the value of MAX_GUESSES.  We can decide at the end to change this if we'd like to change the difficulty of the game.

Idea: At the end of the program, we should test our code with another word, one that has more than 6 distinct letters to make sure that the program doesn't accidentally increment the number of mistakes on a correct game.

# starting my work for this problem
MAX_GUESSES=6 
# we are not changing the above number at all throughout this function, we just want to set our max number, so that we can have the player either win or lose
def play_hangman():
    secret_word="claptrap"
    letters_guessed=[]
    mistakes_made=0
# this is a sanity check for me to ensure that everything is set up properly
# print(secret_word)
# print(letters_guessed)
# print(mistakes_made)
# print(MAX_GUESSES)
play_hangman()

# Problem 2b
# Why can't we use len(letters_guessed) for mistakes_made?

# Answer: We cannot use len(letters_guessed) for mistakes_made because letters_guessed has every letter that the player has guessed. This variable has all letters, whether they be right or wrong stored within. For example, if our secret word is "claptrap" and the player guesses c,l,w, the length of letters_guessed is 3. But we only have one letter that is wrong, w. mistakes_made is intended to count only the incorrect guesses, thus it needs it's own variable assignment.

# Problem 3
Enter the following lines of code in the prompt:

```
for i in "hello": 
  print(i)
for i in ['a', True, 123]:
  print(i)
```

Just as a reminder on how for loops work.

Let's start writing code!  Here's out approach: we'll write functions to take care of smaller tasks that we need to do in hangman, then use them to write the actual game itself.  First define the function word_guessed() which will return True if the player has successfully guessed the word and False otherwise.  For example, if the letters_guessed variable has the value ['a','l','m','c','e','t','r','p','n'] word_guessed() will return True.  If letters_guessed=['e','l','q','t','r','p','n'], words_guessed() will return False.  Hint: you'll want to use a loop.  There are two things you could loop over-the letters in secret_word or the letters in letters_guessed.  Which one do you want to loop over?  Don't just guess here, think!  One of them makes sense and will be a lot easier than the other.  You'll also be using the idea from Problem 1.

# My answer to Problem 3:
I would say that we should loop over the letters which are in secret_word. The word is only guessed if every letter in it is in letters_guessed; this is the same idea as the "A and B and C and..." idea as for_for_all which we discussed in Problem 1. If we were to loop over letters_guessed we would yield the incorrect result. We get the wrong result because letters_guessed contains wrong letters as well. A full list of guess' does not say anything about whether each letter of the word was covered or not.

Our function takes secret_wrod and letters_guessed as inputs since those variables live inside hangman.

# The code I'm writing for Problem 3:
def word_guessed(secret_word,letters_guessed):
    result=True
    for letter in secret_word:
        if letter not in letters_guessed:
            result=False
    return result

# examples with the secret word being "claptrap"
print(word_guessed("claptrap",['a','l','m','c','e','t','r','p','n']))
# we know the above code would print True
print(word_guessed("claptrap",['e','l','q','t','r','p','n']))
# we know the above code would print False because c and a are missing

# my own examples of this
print(word_guessed("claptrap",[]))
# we know the above code would print False because there was nothing guessed
print(word_guessed("claptrap",['c','l','a','p','t','r']))
# we know the above code would print True since repeated letters only need one guess
print(word_guessed("claptrap",['c','l','a','p','t']))
# the above code would print False because r is missing


# Problem 4
What lines of code will take you from list1=['H','e','a','r'] to string1=hear?  Hint: we've talked about string methods like .lower but you might want to look up a method called .join

# my work for problem 4
list1=['H','e','a','r']
string1="".join(list1)
# the above code joins the letters together with no space between them, its similar to that of concatenation
string1=string1.lower()
# the above code is making every letter lowercase so that it is: "hear"

# Problem 5
Now define the function print_guessed() that returns a string that contains the word with a dash '-' in place of letters not guessed yet.  For example, if the letters_guessed variable has value [], print_guessed() will print '--------'.  If the letters_guessed variable has the value ['a','l','m','c','e','t','r','p','n'], print_guessed() will print 'claptrap'.  Hint: there are a lot of ways to go about this.  One way is to iterate through secret_word and append the character you want to print to a list.  Then use the join function to change the list into a string: your last line will look something like return ''.join(character_list)

# my work for problem 5
My function loops through each letter of secret_word. If the player already had guessed the letter it is added to a list, and if it isn't a dash is added. At the end of the funcution .join turns this list into one string as the hint says. Just like word guessed, it takes secret_word and letters_guessed as the inputs since both of those variables essentially live inside play_hangman.

# my code is as follows:
def print_guessed(secret_word,letters_guessed):
    character_list=[]
    for letter in secret_word:
        if letter in letters_guessed:
            character_list.append(letter)
        else:
            character_list.append('-')
    return''.join(character_list)
# these are tests to see if the code runs
print(print_guessed("claptrap",[]))
print(print_guessed("claptrap",['a','l','m','c','e','t','r','p','n']))

# these are my own examples
print(print_guessed("claptrap",['c','a']))
print(print_guessed("claptrap",['z','q']))

# Problem 6
Now write the main game code.  It helps to informally sketch out the code you want to write-this is called pseudocode (an outline of what you're going to code that helps to guide you when you begin writing code).  Here's a rough sketch of pseudocode, although you will want to expand on this.

def play_hangman():
    secret_word="claptrap"
    letters_guessed=[]
    mistakes_made=0

```
continually loop:
  print 'n guesses left' (MAX_GUESSES-mistakes_made)
  print 'word' with dashes for the letters that have not been guessed yet

get letter from the player and make it lowercase
check- has the letter already been guessed?
  if so, tell the player that and then go back to the top, do not count it as a mistake
  if not, add the letter that was guessed to letters_guessed
check- is letter in the secret word?
  if so, tell the player "good guess!"
        then check if the entire word has been guessed
            if so, we should tell the player that they won and get out of the loop
  if not, we should tell the player that the letter that they guessed is wrong
        we will add 1 to mistakes_made
        check if mistakes_made equals MAX_GUESSES
            if so, tell the player that they lose, we reveal the secret word and break
```

Write out some pseudocode that details what you want to do.  It's a good idea to do this in comments within your code file so that you can use this as a guideline to write your code.  Hint: we can use break statements to get out of a loop.  A break behaves very similarly to a return, returning control to the frame in which the function was called without having to be inside of a function structure.  A break just ends the loop once it is called.

# actually writing out the code
while True:
    print(MAX_GUESSES-mistakes_made,"guesses left")
    print(print_guessed(secret_word,letters_guessed))
    letter=input("Guess a letter: ")
    letter=letter.lower()
    if letter in letters_guessed:
        print("You already guessed that letter.")
    else:
        letters_guessed.append(letter)
        
        if letter in secret_word:
            print("Good guess!")
            if word_guessed(secret_word,letters_guessed):
                print("You win! The word was", secret_word)
                break
        else:
            print("That letter is not in the word. Sorry!")
            mistakes_made=mistakes_made+1
            if mistakes_made==MAX_GUESSES:
                print("You lose! The word was",secret_word)
                break
play_hangman()


# Problem 7
You should now have a hangman game that successfully allows you to play on 'claptrap'.  Now let's do a personal extension to make it a bit nicer.  Choose from the following list or propose your own (just make sure you tell me ahead of time).

1. Don't use the word 'claptrap' every time.  Underneath the function play_hangman you should see a commented line that looks like this # secret_word = get_word().  Remove the '#' and the secret word will be a random word each time!  The code is already written for you so, should you choose this extension, your task is to add a comment in the file which explains how that code is actually working.
2. Allow the use the option of guessing the full word early (perhaps by modifying your prompt to say something like 'Enter a letter, or the word 'guess' to try and guess the full word: ')  Then, allow the user to try to enter in the full word.  You may want to take off 2 guesses if they enter an incorrect word.
3. Modify your print_guessed() function such that, in addition to what it already prints out, it prints out the letters the user has not yet guessed. 
4. Create a two-player version of the game where a prompt asks player 1 to pick a secret word (followed perhaps by enough newlines to block what was entered from player 2) and then player 2 is tasked to guess this word.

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
