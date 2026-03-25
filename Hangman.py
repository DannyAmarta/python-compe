import random
words = ("apple", "banana", "coconut", "pineaple")

hangman_art = {0:("   ",
                  "   ",
                  "   "),
               1:(" o ",
                  "   ",
                  "   "),
               2:(" o ",
                  " | ",
                  "   "),
               3:(" o ",
                  "/| ",
                  "   "),
               4:(" o ",
                  "/|\\",
                  "   "),
               5:(" o ",
                  "/|\\",
                  "/  "),
               6:(" o ",
                  "/|\\",
                  "/ \\")}

def display_man(wrong_guesses):
   for line in hangman_art[wrong_guesses]:
       print(line)

def display_hint(hint):
    print(" ".join(hint))
    
def display_answer(answer):
    pass
    

def main():
    wrong_guesses = 0
    word = random.choice(words)
    length = len(word)
    hint = [' _ '] * length
    
    while wrong_guesses < 7:
        display_man(wrong_guesses)
        display_hint(hint)
        
        guess = input('Enter the word')
        if guess in word:
            for i in range (length):
                if word[i] == guess:
                    hint[i] = guess
        else:
            wrong_guesses +=1
    
if __name__ == '__main__':
    main()