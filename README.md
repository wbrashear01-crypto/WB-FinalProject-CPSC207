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

# Problem 2
We're going to start by storing the state of the game in variables at the top of the function play_hangman.  The state is a complete description of all of the information about the name.  For hangman, we need to store 3 pieces of information:

secret_word: the word they are trying to guess (string)
letters_guessed: the letters that they have guessed to so far (list)
mistakes_made: the number of incorrect guessed they've made so far (int)

For now, set secret_word to be "claptrap".  Once we've finished out program and got it working, then we'll change the secret_word to be get_word(), a function that pulls a random word from the file words.txt.  This function is already defined for you.  (This is called incremental programming-instead of trying to get everything right the first time, we'll get the basic program working then incrementally add small portions of the code.)  "claptrap" was selected because it's reasonably long and has duplicate letters.  Hopefully that will allow us to catch any bugs we might make.

Question: why can't we used len(letters_guessed) for mistakes_make?

Note the constant variable underneath the helper code sets MAX_GUESSES=6.  Constant just means that we won't change it.  This isn't enforced so be careful not to accidentally change the value of MAX_GUESSES.  We can decide at the end to change this if we'd like to change the difficulty of the game.

Idea: At the end of the program, we should test our code with another word, one that has more than 6 distinct letters to make sure that the program doesn't accidentally increment the number of mistakes on a correct game.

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

# Problem 4
What lines of code will take you from list1=['H','e','a','r'] to string1=hear?  Hint: we've talked about string methods like .lower but you might want to look up a method called .join

# Problem 5
Now define the function print_guessed() that returns a string that contains the word with a dash '-' in place of letters not guessed yet.  For example, if the letters_guessed variable has value [], print_guessed() will print '--------'.  If the letters_guessed variable has the value ['a','l','m','c','e','t','r','p','n'], print_guessed() will print 'claptrap'.  Hint: there are a lot of ways to go about this.  One way is to iterate through secret_word and append the character you want to print to a list.  Then use the join function to change the list into a string: your last line will look something like return ''.join(character_list)

# Problem 6
Now write the main game code.  It helps to informally sketch out the code you want to write-this is called pseudocode (an outline of what you're going to code that helps to guide you when you begin writing code).  Here's a rough sketch of pseudocode, although you will want to expand on this.

```
continually loop:
  print 'n guesses left'
  print 'word'

get letter in lowercase
check- has the letter already been guessed?
  if so, what should I do?
  if not, what should I do?
check- is letter in word?
  if so, what should I do?
  if not, what should I do?
```

Write out some pseudocode that details what you want to do.  It's a good idea to do this in comments within your code file so that you can use this as a guideline to write your code.  Hint: we can use break statements to get out of a loop.  A break behaves very similarly to a return, returning control to the frame in which the function was called without having to be inside of a function structure.  A break just ends the loop once it is called.

# Problem 7
You should now have a hangman game that successfully allows you to play on 'claptrap'.  Now let's do a personal extension to make it a bit nicer.  Choose from the following list or propose your own (just make sure you tell me ahead of time).

1. Don't use the word 'claptrap' every time.  Underneath the function play_hangman you should see a commented line that looks like this # secret_word = get_word().  Remove the '#' and the secret word will be a random word each time!  The code is already written for you so, should you choose this extension, your task is to add a comment in the file which explains how that code is actually working.
2. Allow the use the option of guessing the full word early (perhaps by modifying your prompt to say something like 'Enter a letter, or the word 'guess' to try and guess the full word: ')  Then, allow the user to try to enter in the full word.  You may want to take off 2 guesses if they enter an incorrect word.
3. Modify your print_guessed() function such that, in addition to what it already prints out, it prints out the letters the user has not yet guessed. 
4. Create a two-player version of the game where a prompt asks player 1 to pick a secret word (followed perhaps by enough newlines to block what was entered from player 2) and then player 2 is tasked to guess this word.
