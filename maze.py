import sys

class Node():
    def __init__(self, state, parent, action):
        self.state = state
        self.parent = parent
        self.action = action

class StackFrontier():
    def __init__(self):
        self.frontier = []

    def add(self, node):
        self.frontier.append(node)

    def contains_state(self, state):
        return any(node.state == state for node  in self.frontier)

    def is_empty(self):
        return len(self.frontier) == 0

    def remove(self):
         if self.is_empty():
             raise Exception("Stop here! Frontier is empty")
         else:
             node = self.frontier[-1]
             self.frontier = self.frontier[:-1]
             return node

class QueueFrontier(StackFrontier):
    def remove(self):
        if self.is_empty():
            raise Exception("Stop here! Frontier is empty")
        else:
            node = self.frontier[0]
            self.frontier = self.frontier[1:]
            return node

class Maze():
    def __init__(self, filename):
        with open(filename) as file:
            contents = file.read()

        if contents.count("A") != 1:
            raise Exception("Double starting points exist. Maze must have exactly one starting point")

        if contents.count("B") != 1:
            raise Exception("Double ending points exist. Maze must have exactly one goal")

        #To determine height and width of the maze

        contents = contents.splitlines()
        self.height = len(contents)
        self.width = max(len(line) for line in contents)

        # keep track of walls

        self.walls = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                try:
                    if contents[i][j] == "A":
                        self.start = (i, j)
                        row.append(False)

                    elif contents[i][j] == "B":
                        self.goal = (i, j)
                        row.append(False)

                    elif contents[i][j] == " ":
                        row.append(False)

                    else:
                        row.append(True)

                except IndexError:
                        row.append(False)

            self.walls.append(row)
        self.solution = None

    def print(self):

        solution = self.solution[1] if self.solution is not None else None

        for i, row in enumerate(self.walls):
            print()
            for j, col in enumerate(row):
                if col:
                    print("█", end="")
                elif (i,j) == self.start:
                    print("A", end=" ")
                elif (i,j) == self.goal:
                    print("B", end=" ")
                elif solution is not None and (i, j) in solution:
                    print("*", end=" ")
                else:
                    print(" ", end=" ")
            print()
        print()

    def neighbours(self, state):
        row, col = state

        candidates = [
            ("up", (row - 1, col)),
            ("down", (row + 1, col)),
            ("left", (row, col - 1)),
            ("right", (row, col + 1)),
        ]
        result = []

        for action, (r, c) in candidates:
            if 0 <= r < self.height and 0 <= c < self.width and not self.walls[r][c]:
                result.append((action, (r,c)))
        return result

    def solve(self):
        """Find a solution to maze, if only one exsists"""
        #keep track of number of states explored

        self.explored_states = 0
        #Initializing a node to start with
        start = Node(state=self.start, parent=None, action=None)
        frontier = StackFrontier()
        frontier.add(start)

        #empty explored set
        self.explored = set()

        #Keeps going on until a solution is found
        while True:
            if frontier.is_empty():
                raise Exception("Empty Frontier, No Solution")
            #remove a node from frontier
            node = frontier.remove()
            self.explored_states += 1

            #If node is the goal then we have a solution
            if node.state == self.goal:
                actions=[]
                cells=[]

                while node.parent is not None:
                    actions.append(node.action)
                    cells.append(node.state)
                    node = node.parent

                actions.reverse()
                cells.reverse()
                self.solution = (actions, cells)
                return

            self.explored.add(node.state)

            #Add neighbours to the frontier
            for action, state in self.neighbours(node.state):
                if not frontier.contains_state(state) and state not in self.explored:
                    child = Node(state = state, parent=node, action=action)

                    frontier.add(child)

    def output_image(self, filename, show_solution=True, show_explored=False):
        from PIL import Image, ImageDraw
        cell_size = 50
        cell_border = 2

        #Create a blank canvas
        img = Image.new("RGBA", (self.width * cell_size, self.height * cell_size), "black")

        draw = ImageDraw.Draw(img)

        solution = self.solution[1] if  self.solution is not None else None

        for i, row in enumerate(self.walls):
            for j, col in enumerate(row):
                if col:
                    fill = (40, 40, 40)
                elif (i,j) == self.start:
                    fill = (255, 0, 0)
                elif (i,j) == self.goal:
                    fill = (0, 171, 28)
                elif solution is not None and show_solution and (i,j) in solution:
                    fill = (220, 235, 113)
                elif solution is not None and show_explored and (i,j) in self.explored:
                    fill = (212, 97, 85)
                else:
                    fill = (237, 240, 252)
                #draw cells

                draw.rectangle(
                    ([(j * cell_size + cell_border, i * cell_size + cell_border),
                    ((j+1) * cell_size - cell_border, (i+1) * cell_size - cell_border)]),
                    fill = fill
                )

        img.save(filename)

if len(sys.argv) != 2:
    sys.exit("Usage: python maze.py maze1.txt")

m = Maze(sys.argv[1])
print("Maze:")
m.print()
print("Solving...")
m.solve()
print("States explored = ", m.explored_states)
print("Solution:")
m.print()
m.output_image("maze.png", show_explored=True)


















