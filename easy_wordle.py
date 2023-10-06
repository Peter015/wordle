from wordle import *

def filter_word_list(words, clues):
  """
  Gives a list of possible words based on previous guesses and clues.
  
  Accepts the list of words, and the previous clues. Returns a list of
  words that could possibly be the secret word
  """
  # Set to avoid duplicates
  possible_words = set()

  for word in words:
    word = word.upper() # Uppercase??

    # To use later
    matches_previous_clues = True

    for guess, clue in clues:
      generated_clue = check_word(word, guess)
      if generated_clue != clue:
        # DO NOT add to the possible_words set
        matches_previous_clues = False
        break

    if matches_previous_clues:
      possible_words.add(word.lower())
    
        
  return list(possible_words)
