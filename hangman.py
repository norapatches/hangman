from os import getcwd
from pyfiglet import Figlet
from random import randint
from sys import exit

ASSETS : list[str] = [
    '\n',
    '''
       
       
       
       
       
       
=========''',
    '''
       
      |
      |
      |
      |
      |
=========''',
    '''
  +---+
      |
      |
      |
      |
      |
=========''',
    '''
  +---+
  |   |
      |
      |
      |
      |
=========''',
    '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''',
    '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''',
    '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''',
    '''
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========''',
    '''
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========''',
    '''
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
========='''
]
TXT_PATH : str = f'{getcwd()}/words.txt'

class Player:
    def __init__(self) -> None:
        self._errors : int = 0
        self._won : bool = False
        self._wrong_guesses : list[str] = []
        self._correct_guesses : list[str] = []
    
    def guess(self, solution : list[str], guessed : list[str]) -> None:
        letter: str = ''
        while len(letter) != 1 or not letter.isalpha() or letter in self._wrong_guesses or letter in self._correct_guesses:
            try:
                letter = input('Letter: ').upper().strip()
            except KeyboardInterrupt:
                exit('\nRun aborted.')
        
        if letter in solution:
            self._correct_guesses.append(letter)
            self._correct_guesses.sort()

            for idx in range(len(solution)):
                if letter == solution[idx]:
                    guessed[idx] = solution[idx]
        else:
            self._errors += 1
            self._wrong_guesses.append(letter)
            self._wrong_guesses.sort()
    
    @property
    def errors(self) -> int:
        return self._errors
    
    @property
    def wrong_guesses(self) -> list[str]:
        return self._wrong_guesses
    
    @property
    def correct_guesses(self) -> list[str]:
        return self._correct_guesses
    
    @property
    def won(self) -> bool:
        return self._won


def _intro_text(figlet : Figlet) -> None:
    figlet.setFont(font='bulbhead')
    print(figlet.renderText('HANGMAN'))
    figlet.setFont(font='digital')
    print(figlet.renderText('Guess the word!'))


def _read_words(file_path : str) -> list[str]:
    with open(file_path, 'r') as file:
        _words = [line.upper().strip() for line in file]
    return _words


def _choose_word(words : list[str]) -> tuple[list[str], list[str]]:
    _n = randint(0, len(words) - 1)
    _chosen = words[_n]
    _spelled = [letter for letter in _chosen]
    _guessed = [' ' if letter == ' ' else '-' if letter == '-' else '_' for letter in _chosen]

    return _spelled, _guessed


def _display_word(guessed : list[str]) -> str:
    _word = ''
    for char in guessed:
        _word += char.upper()
    return _word


def _draw_hangman(errors : int) -> str:
    if errors < 0 or errors > 10:
        raise ValueError
    return ASSETS[errors]


def main() -> None:
    try:
        words = _read_words(TXT_PATH)
    except FileNotFoundError:
        exit('words.txt not in working directory')
    
    figlet = Figlet()
    
    _intro_text(figlet)

    solution, guessed = _choose_word(words)
    player = Player()

    print(f'Guess the {len(solution)} letter word!')

    while player.errors < 10 and guessed != solution:
        print('###############')
        print('WORD: ' + _display_word(guessed))
        if player.wrong_guesses:
            print(f'Wrong guesses: {_display_word(player.wrong_guesses)}')
        print(_draw_hangman(player.errors))

        player.guess(solution, guessed)

        if guessed == solution:
            print('WORD: ' + _display_word(guessed))
            print('###############')
            figlet.setFont(font='colossal')
            print(figlet.renderText('W I N'))
            print(f'The word was {_display_word(solution)}.')
            return
    
    print(_draw_hangman(player.errors))
    print('###############')
    figlet.setFont(font='poison')
    print(figlet.renderText('L O S E'))
    print(f'The word was {_display_word(solution)}.')
    return


if __name__ == '__main__':
    main()

