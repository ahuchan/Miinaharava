import random

# Ruudukon koko ja miinojen määrä
GRID_SIZE = 10
NUM_MINES = 10

# Funktio, joka määrittää alkuperäisen ruudukon, jossa kaikki solut piilotetaan
def create_grid():
    return [['X' for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]

# Miinojen satunnainen sijoittaminen
def place_mines():
    mines = []
    while len(mines) < NUM_MINES:
        y = random.randint(0, GRID_SIZE - 1)
        x = random.randint(0, GRID_SIZE - 1)
        if (x, y) not in mines:
            mines.append((x, y))
    return mines

# Funktio, joka laskee miinojen määrä viereisissä ruuduissa
def count_adjacent_mines(x, y):
    count = 0
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if (dx, dy) == (0, 0):
                continue
            if 0 <= x + dx < GRID_SIZE and 0 <= y + dy < GRID_SIZE and (x + dx, y + dy) in mines:
                count += 1
    return count

# Funktio, joka paljastaa ruudut
def reveal(x, y):
    if grid[x][y] != 'X':
        return
    adjacent_mines = count_adjacent_mines(x, y)
    if adjacent_mines == 0:
        grid[x][y] = ' '
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if 0 <= x + dx < GRID_SIZE and 0 <= y + dy < GRID_SIZE: reveal(x + dx, y + dy)
    else:
        grid[x][y] = str(adjacent_mines)


# Funktio, joka tulostaa ruudukkoa
def print_grid():
    print('  ', end='')
    for x in range(GRID_SIZE):
        print(x, end=' ')
    print()
    print('  ', end='')
    print('-' * (GRID_SIZE * 2))
    for y in range(GRID_SIZE):
        print(y, end='|')
        for x in range(GRID_SIZE):
            print(grid[x][y], end=' ')
        print()

# Funktio, joka paljastaa kaikki miinat
def paljasta_miinat():
    for x, y in mines:
        grid[x][y] = '*'

# Funktio, joka kysyy halutaanko aloittaa uusi peli
def uusi_peli():
    while True:
        response = input('Uusi peli? (k/e) ').lower()
        if response == 'k':
            return True
        elif response == 'e':
            return False

# Voitto ja häviö muuttujat
voitot = 0
häviöt = 0

# Loop
while True:
    # Luo peliä
    grid = create_grid()
    mines = place_mines()
    
    # Pelaa peliä
    while True:
        print_grid()
        try:
            x = int(input('Anna Y: '))
            y = int(input('Anna X: '))
            if not (0 <= x < GRID_SIZE and 0 <= y < GRID_SIZE):
                print('Anna kelvollinen luku (0-9)')
                continue
            if (x, y) in mines:
                print('Osuit miinaan. Peli on ohi!')
                paljasta_miinat()
                print_grid()
                häviöt += 1
                break
            reveal(x, y)
            revealed_cells = sum(1 for row in grid for cell in row if cell != 'X')
            if revealed_cells == GRID_SIZE * GRID_SIZE - NUM_MINES:
                print('Voitit!')
                voitot += 1
                break
        except ValueError:
            print('Anna kelvollinen luku (0-9)')
    
    # Tallenna tulokset tiedostoon
    with open('tulokset.txt', 'w') as f:
        f.write(f'V: {voitot}\n')
        f.write(f'H: {häviöt}\n')

    # Uusi peli?
    if not uusi_peli():
        break