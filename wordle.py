import words
import random

def check_word(secret, guess):
  """
  Checks a word that is inputed as a guess and generates the clue.

  Secret input is a string representation of the secret word.

  Guess is a string representation of the user's guess.

  Returns a list of length five 3cnotaining strings "Green", "Yellow"
  or "Grey" where the color corrisponds with the associated index of
  guess.
  """
  result = [ "grey", "grey", "grey", "grey", "grey" ]
  secret = list(secret)
  guess  = list(guess)

  # quick check to see if the guess is correct. This is done
  # because it is easy to check and there is no reason to go through
  # all the below steps if they are equal
  if secret == guess:
    return [ "green", "green", "green", "green", "green" ]

  # Get greens first
  for i in range(len(guess)):
    if secret[i] == guess[i]:
      result[i] = "green"
      # Mark as used (to avoid double letter problems)
      secret[secret.index(guess[i])] = "0"
      guess[i] = "-" # Mark as used

  # Now get yellows
  for i in range(len(guess)):
    if guess[i] in secret:
      result[i] = "yellow"
      secret[secret.index(guess[i])] = "0" # Mark as used
      guess[i] = "-" # Mark as used
      
  return result


def known_word(clues):
  """
  Outputs the known position of each letter. For example, __ING where
  positions which have not seen a green clue are presented as _ and
  positions which have received a green clue are the known letter.
  
  Accepts a list of tuples that represents the hints that were given
  to the guesser previously.
  
  Returns the known position of each letter.
  """
  # Default no letters known
  letters = list("_____")

  # If there is no clues yet then return the default of no known letters
  if len(clues) == 0:
    return "_____"

  for word, colors in clues:
    for i in range(len(colors)):
      if colors[i] == "green":
        letters[i] = word[i]
        
  # list => string
  return "".join(letters)
  

def no_letters(clues):
  """
  Gets the letters that are known NOT to be in the list, in
  alphabetical order and all caps. If there is a double letter, then
  the word is not included in the list, even if the letter is guessed
  in a situation it would normally show as grey.
  
  Accepts a list of tuples that represents the hints that were given
  to the guesser previously. Returns a string of letters we know are
  not in the word, in alphabetical order.
  """
  # Use a set to avoid duplicates
  letters_not_in_word = set()

  for word, colors in clues:
    for i in range(len(colors)):
      if colors[i] == "grey" and word[i] not in word[i+1:]:
        letters_not_in_word.add(word[i])

  return "".join(sorted(letters_not_in_word))


def yes_letters(clues):
  """
  The opposite of no_letters. Returns the letters that are known to be
  in the list.

  Accepts a list of tuples that represents the hints that were given.
  Returns a string of letters that are in the word, in alphabetical
  order.
  """
  letters_in_word = set()

  for word, colors in clues:
    for i in range(len(colors)):
      if colors[i] == "green" or colors[i] == "yellow":
        letters_in_word.add(word[i])

  return "".join(sorted(letters_in_word))

def game(secret):
  """
  Implements the game. Takes a string that is the secret word. returns
  an int for error handling purposes
  """
  clues = []

  print("Known Word: _____")
  
  guess = input("Enter a guess:\n")

  result = check_word(secret, guess)
  
  while result != [ "green", "green", "green", "green", "green" ]:
    print("Known Word: " + known_word(clues))
    clues.append((guess, result))
    print(result)
    guess = input("Incorrect! Enter another guess:\n")
