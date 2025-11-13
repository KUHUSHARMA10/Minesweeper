import itertools # a module with functions that help you make combinations, permutations,infinite sequence.
import random # gives you tools to make random choices, shuffle lists, generate random numbers.
import copy  # Needed for deepcopy in AI knowledge handling

class Minesweeper:
    """
    Minesweeper game representation
    It will store the board, the mine positions, 
    and provide helper functions for the AI or player to query.
    """

    def __init__(self, height=8, width=8, mines=8):
        # Set the dimensions and number of mines
        self.height = height #objects
        self.width = width
        self.mines = set()  # Store coordinates of mines if you use a list instead of a set then dupicates

        # Initialize empty board (False = no mine)
        self.board = []
        for i in range(self.height): # loop through the rows
            row = [] # new row
            for j in range(self.width):
                row.append(False) # add False for every column (meaning no mine here).
            self.board.append(row) # stick the new row back into the board

        # Randomly place mines
        while len(self.mines) != mines: # how many mines we’ve placed so far,  and the mines that we have set by default 8
            i = random.randrange(height)
            j = random.randrange(width)
            if not self.board[i][j]:  # Only place mine if cell is empty
                self.mines.add((i, j))
                self.board[i][j] = True # entire board is false and now true so we know where the mines are

        # Track mines found by player
        self.mines_found = set() #to keep track of the mines the player has correctly flagged or discovered while playing.

    def print(self): # method
        """
        Prints the Minesweeper board for debugging.
        'X' represents a mine.
        """
        for i in range(self.height): 
            print("--" * self.width + "-")
            for j in range(self.width):
                if self.board[i][j]: # == true
                    print("|X", end="")  # Mine print a col border |
                else:
                    print("| ", end="")  # Empty cell
            print("|") # | |X| |
        print("--" * self.width + "-")
        """ 3x3 with mines at (0,1) and (2,2).
        -------
        | |X| | | for the 1st cell, |x for the second cel, | for thr third cell and | at the end of the row
        -------
        | | | |
        -------
        | | |X|
        -------
        """

    def is_mine(self, cell): #method which takes cellreturns t or f
        """Returns True if the specified cell is a mine."""
        i, j = cell
        return self.board[i][j]
    

    def nearby_mines(self, cell):
        """
        Returns the number of mines adjacent to a cell.
        Checks all 8 surrounding cells.
        """
        count = 0 # how many mines are there next to that cell
        for i in range(cell[0] - 1, cell[0] + 2):
            for j in range(cell[1] - 1, cell[1] + 2):
                if (i, j) == cell:
                    continue  # Skip the cell itself
                if 0 <= i < self.height and 0 <= j < self.width:
                    if self.board[i][j]:
                        count += 1
        return count

    def won(self):
        """Returns True if all mines have been found."""
        return self.mines_found == self.mines


class Sentence:
    """
    Logical statement about the Minesweeper game.
    Represents a set of cells and the count of mines among them.
    """

    def __init__(self, cells, count):
        self.cells = set(cells)
        self.count = count

    def __eq__(self, other): #Lets Python check if two sentences are identical (same cells + same count).
        return self.cells == other.cells and self.count == other.count 
    #when two objects should be considered equal. Without this, python just checks if they’re the same object in memory.

    def __str__(self): #tells Python how to show them when printing
        return f"{self.cells} = {self.count}"

    def known_mines(self):
        """Returns cells known to be mines (count == number of cells)."""
        if self.count == len(self.cells):
            return set(self.cells)
        return set()  # No certain mines

    def known_safes(self):
        """Returns cells known to be safe (count == 0)."""
        if self.count == 0:
            return set(self.cells)
        return set()  # No certain safes

    def mark_mine(self, cell):
        """Updates sentence when a cell is known to be a mine."""
        if cell in self.cells:
            self.cells.remove(cell)
            self.count -= 1  # Reduce mine count as it's already accounted

    def mark_safe(self, cell):
        """Updates sentence when a cell is known to be safe."""
        if cell in self.cells:
            self.cells.remove(cell)


class MinesweeperAI:
    """
    AI agent for playing Minesweeper.
    Tracks knowledge of the board and makes moves.
    """

    def __init__(self, height=8, width=8):
        self.height = height
        self.width = width

        # Track moves made and known mines/safes
        self.moves_made = set()
        self.mines = set()
        self.safes = set()

        # Knowledge base: list of Sentences
        self.knowledge = []

    def mark_mine(self, cell):
        """Mark a cell as a mine and update all knowledge."""
        self.mines.add(cell)
        for sentence in self.knowledge:
            sentence.mark_mine(cell)

    def mark_safe(self, cell):
        """Mark a cell as safe and update all knowledge."""
        self.safes.add(cell)
        for sentence in self.knowledge:
            sentence.mark_safe(cell)

    def add_knowledge(self, cell, count):
        """
        Called when the board reveals a safe cell and number of nearby mines.
        Updates AI knowledge with new information.
        """
        # 1. Mark the move as made
        self.moves_made.add(cell)

        # 2. Mark the cell as safe
        self.mark_safe(cell)

        # 3. Create a new sentence for unknown neighbors
        cells = set()
        count_cpy = copy.deepcopy(count)
        close_cells = self.return_close_cells(cell)
        for cl in close_cells:
            if cl in self.mines:
                count_cpy -= 1  # Already known mine
            if cl not in self.mines | self.safes:
                cells.add(cl)  # Only add unknown cells

        new_sentence = Sentence(cells, count_cpy)
        if len(new_sentence.cells) > 0:
            self.knowledge.append(new_sentence)

        # 4. Check knowledge for new safes or mines
        self.check_knowledge()

        # 5. Extra inference from subset relationships
        self.extra_inference()

    def return_close_cells(self, cell):
        """Returns all cells within 1 row/column of a given cell."""
        close_cells = set()
        for i in range(self.height):
            for j in range(self.width):
                if abs(cell[0] - i) <= 1 and abs(cell[1] - j) <= 1 and (i, j) != cell:
                    close_cells.add((i, j))
        return close_cells

    def check_knowledge(self):
        """Check all sentences to mark new safes or mines."""
        knowledge_copy = copy.deepcopy(self.knowledge)
        for sentence in knowledge_copy:
            # Remove empty sentences
            if len(sentence.cells) == 0:
                try:
                    self.knowledge.remove(sentence)
                except ValueError:
                    pass

            # Check for known mines and safes
            for mine in sentence.known_mines():
                self.mark_mine(mine)
            for safe in sentence.known_safes():
                self.mark_safe(safe)

    def extra_inference(self):
        """
        Make new inferences based on subset relationships between sentences.
        If sentence1.cells ⊆ sentence2.cells, a new sentence can be inferred.
        """
        for sentence1 in self.knowledge:
            for sentence2 in self.knowledge:
                if sentence1 == sentence2:
                    continue  # Skip same sentence
                if sentence1.cells.issubset(sentence2.cells):
                    new_cells = sentence2.cells - sentence1.cells
                    new_count = sentence2.count - sentence1.count
                    new_sentence = Sentence(new_cells, new_count)
                    # Mark inferred mines and safes
                    for mine in new_sentence.known_mines():
                        self.mark_mine(mine)
                    for safe in new_sentence.known_safes():
                        self.mark_safe(safe)

    def make_safe_move(self):
        """Return a safe move that has not been made yet."""
        for move in self.safes - self.moves_made:
            return move
        return None  # No safe moves available

    def make_random_move(self):
        """Return a random move that is not a mine or already made."""
        available_moves = [
            (i, j) for i in range(self.height) for j in range(self.width)
            if (i, j) not in self.moves_made | self.mines
        ]
        if available_moves:
            return random.choice(available_moves)
        return None  # No moves available
