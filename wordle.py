import words
import random

def check_word(secret, guess):
  """
  Checks a word that is inputed as a guess and generates the clue.

  Secret input is a string representation of the secret word.

  Guess is a string representation of the user's guess.

  Returns a list of length five containing strings "Green", "Yellow"
  or "Grey" where the color corrisponds with the associated index of
  guess.
  """
  if len(guess) != 5:
    return -1
  
  if not (guess in words.words):
    return -2
  
  result = []
  secret = list(secret)
  guess  = list(guess)

  for secret_letter, guess_letter in zip(secret, guess):
    if secret_letter == guess_letter:
      result.append("green")
      secret[secret.index(guess_letter)] = "0"
    elif guess_letter in secret:
      result.append("yellow")
      secret[secret.index(guess_letter)] = "0"
    else:
      result.append("grey")
      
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
  letters = list("_____")
  
  for word, colors in clues:
    print(word)
    for color in colors:
      print(color)
      if color == "green":
        letters[colors.index(color)] = word[colors.index(color)]
        colors[colors.index(color)] = "0"
        
  print("".join(letters))
  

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

def game(secret):
  """
  Implements the game. Takes a string that is the secret word. returns
  an int for error handling purposes
  """
  clues = []
  
  guess = input("Enter a guess:\n")
  while check_word(secret, guess) != [ "green", "green", "green", "green", "green" ]:
    if check_word == -2:
      clues.append((guess, check_word(secret, guess)))
      guess = input("Please insert a valid input!\n")
      check_word(secret, guess)
    elif check_word == -1:
      clues.append((guess, check_word(secret, guess)))
      guess = input("Please make sure your word is 5 letters long!\n")
      check_word(secret, guess)
    else:
      clues.append((guess, check_word(secret, guess)))
      guess = input("Incorrect! Enter another guess:\n")
      check_word(secret, guess)
      
def main():
  """
  Main function
  """
  secret = words.words[random.randrange(len(words.words))]
  return game(secret)
  
if __name__ == "__main__":
  main()
