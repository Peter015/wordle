import words
import random

def get_secret():
  """
  Gets a random word from the words list.

  Takes no inputs. Returns a string.
  """
  return words.words[random.randrange(len(words.words))]

def check_word(secret, guess):
  """
  Checks a word that is inputed as a guess and generates the clue.

  Secret input is a string representation of the secret word.

  Guess is a string representation of the user's guess.

  Returns a list of length five containing strings "Green", "Yellow"
  or "Grey" where the color corrisponds with the associated index of
  guess.
  """
  pass

def known_word(clues):
  """
  Outputs the known position of each letter. For example, __ING where
  positions which have not seen a green clue are presented as _ and
  positions which have received a green clue are the known letter.
  
  Accepts a list of tuples that represents the hints that were given
  to the guesser previously.

  Returns the known position of each letter.
  """
  pass

def no_letters(clues):
  """
  Gets the letters that are known NOT to be in the list, in
  alphabetical order and all caps. If there is a double letter, then
  the word is not included in the list, even if the letter is guessed
  in a situation it would normally show as grey.
  
  Accepts a list of tuples that represents the hints that were given
  to the guesser previously. Returns a list of letters we know are not
  in the word.
  """
  pass

def yes_letters(clues):
  """
  The opposite of no_letters. Returns the letters that are known to be
  in the list.

  Accepts a list of tuples that represents the hints that were given.
  Returns a list of letters that are in the word
  """
  pass

def game():
  """
  Implements the wordle game. Does not accept arguments or return
  anything.
  """
  pass

def main():
  pass

if __name__ == "__main__":
  main()
