"""Generator chwytliwych nagłówków."""

import random

# Definicja stałych:
OBJECT_PRONOUNS = ['Her', 'Him', 'Them']
POSSESIVE_PRONOUNS = ['Her', 'Him', 'Their']
PERSONAL_PRONOUNS = ['She', 'He', 'They']
STATES = ['california', 'Texas', 'Florida', 'New York', 'Pensylvania',
          'Illinois', 'Ohio', 'Georgia', 'North Carolina', 'Michigan']
NOUNS = ['Athlete', 'Clown', 'Shovel', 'Paleo Diet', 'Doctor', 'Parent',
         'Cat', 'Dog', 'Chicken', 'Robot', 'Video Game', 'Avocado',
         'Plastic Straw', 'Serial Killer', 'Telephone Psychic']
PLACES = ['House', 'Attic', 'Bank Deposit Box', 'School', 'Basement', 
          'Workplace', 'Donut Shop', 'Apocalypse Bunker']
WHEN = ['Soon', 'This Year', 'Later Today', 'RIGHT NOW', 'Next Week']

def main():
    print('Generator chwytliwych nagłówków')
    print()

    print('Nasza angielskojęzyczna strona musi przyciągać ludzi, ' \
    'by zobaczyli umieszczone na niej reklamy!')
    while True:
        print('Wpisz liczbę nagłówków do wygenerowania:')
        response = input('> ')
        if not response.isdecimal():
            print('Proszę podać liczbę.')
        else:
            numberOfHeadlines = int(response)
            break   # Wyjdź z pętli gdy zostanie podana wielkość liczbowa.

    for i in range(numberOfHeadlines):
        clickbaitType = random.randint(1, 8)

        if clickbaitType == 1:
            hedline = generateAreMillenialskKillingHeadline()
        elif clickbaitType == 2:
            hedline = generateWhatYouDontKnowHeadline()
        elif clickbaitType == 3:
            hedline = generateBigCompaniesHateHerHeadline()
        elif clickbaitType == 4:
            hedline = generateYouWantBeliveHeadline()
        elif clickbaitType == 5:
            hedline = generateDontWantYouKnowHeadline()
        elif clickbaitType == 6:
            hedline = generateGiftIdeaHeadline()
        elif clickbaitType == 7:
            hedline = generateReasonsWhyHeadline()
        elif clickbaitType ==8:
            hedline = generateJobAutomatedHeadline()
        print(f"{i+1}. {hedline}")

    print()

    website = random.choice(['wobsite', 'blag', 'Facebuuk', 'Googles',
                             'Facesbook', 'Tweedie', 'Pastagram'])
    when = random.choice(WHEN).lower()
    print('Post these to our', website, when, 'or you\'re fired!')

# Każda z tych funkcji zwraca różny rodzaj nagłówka:
def generateAreMillenialskKillingHeadline():
    noun = random.choice(NOUNS)
    return 'Are Millenials Killing the {} Industry?'.format(noun)

def generateWhatYouDontKnowHeadline():
    noun = random.choice(NOUNS)
    pluralNoun = random.choice(NOUNS) + 's'
    when = random.choice(WHEN)
    return 'Without This {}, {} Coul Kill You {}'.format(noun, pluralNoun, when)
        
def generateBigCompaniesHateHerHeadline():
    pronoun = random.choice(OBJECT_PRONOUNS)
    state = random.choice(STATES)
    noun1 = random.choice(NOUNS)
    noun2 = random.choice(NOUNS)
    return 'Big Companies Hate {}! See How This {} {} Invented a Cheaper {}'.format(pronoun, state, noun1, noun2)
        
def generateYouWantBeliveHeadline():
    state = random.choice(STATES)
    noun = random.choice(NOUNS)
    pronoun = random.choice(POSSESIVE_PRONOUNS)
    place = random.choice(PLACES)
    return 'You Won\'t Belive What This {} {} Gound in {} {}'.format(state, noun, pronoun, place)
        
def generateDontWantYouKnowHeadline():
    pluralNoun1 = random.choice(NOUNS) + 's'
    pluralNoun2 = random.choice(NOUNS) + 's'
    return 'What {} Don\'t Want You To Know About {}'.format(pluralNoun1, pluralNoun2)
       
def generateGiftIdeaHeadline():
    number = random.randint(7, 15)
    noun = random.choice(NOUNS)
    state = random.choice(STATES)
    return '{} Gift Ideas to Give Your {} From {}'.format(number, noun, state)

def generateReasonsWhyHeadline():
    number1 = random.randint(3, 19)
    pluralNoun = random.choice(NOUNS) + 's'
    # Zmienna number2 powinna być większa od zmiennej number1:
    number2 = random.randint(1, number1)
    return '{} Reasons Why {} Are More Interesting Than You Think (Number {}' \
    'Will Surprise You!)'.format(number1, pluralNoun, number2)

def generateJobAutomatedHeadline():
    state = random.choice(STATES)
    noun = random.choice(NOUNS)

    i = random.randint(0, 2)
    pronoun1 = POSSESIVE_PRONOUNS[i]
    pronoun2 = PERSONAL_PRONOUNS[i]
    if pronoun1 == 'Their':
        return 'This {} {} Didn\'t Think Tobots Would Take {} Job. {} Were' \
        'Wrong.'.format(state, noun, pronoun1, pronoun2)
    else:
        return 'This {} {} Didn\'t Think Tobots Woul Take {} Job. {} Was' \
        'Wrong.'.format(state, noun, pronoun1, pronoun2)
    
# Jeśli program został uruchomiony (a nie zaimportowany), rozpocznij grę:
if __name__ == '__main__':
    main()
