def create_solved_cube():
    return {
        'U': [['W'] * 3 for _ in range(3)],
        'D': [['Y'] * 3 for _ in range(3)],
        'F': [['R'] * 3 for _ in range(3)],
        'B': [['O'] * 3 for _ in range(3)],
        'L': [['G'] * 3 for _ in range(3)],
        'R': [['B'] * 3 for _ in range(3)],
    }
def rotate_face(face, clockwise=True):
    if clockwise:
        return [list(reversed(col)) for col in zip(*face)]
    else:
        return [list(col) for col in zip(*reversed(face))]
def move(cube, move):
    face = move[0]
    clockwise = True if len(move) == 1 else False
    cube[face] = rotate_face(cube[face], clockwise)
    if face == 'U':
        adj = ['F', 'R', 'B', 'L']
        idx = [(0, i) for i in range(3)]
    elif face == 'D':
        adj = ['F', 'L', 'B', 'R']
        idx = [(2, i) for i in range(3)]
    elif face == 'F':
        adj = ['U', 'R', 'D', 'L']
        idx = [(2, i) for i in range(3)], [(i, 0) for i in range(3)], [(0, i) for i in range(3)], [(i, 2) for i in range(3)]
    elif face == 'B':
        adj = ['U', 'L', 'D', 'R']
        idx = [(0, i) for i in range(3)], [(i, 0) for i in reversed(range(3))], [(2, i) for i in reversed(range(3))], [(i, 2) for i in range(3)]
    elif face == 'L':
        adj = ['U', 'F', 'D', 'B']
        idx = [(i, 0) for i in range(3)], [(i, 0) for i in range(3)], [(i, 0) for i in reversed(range(3))], [(i, 2) for i in reversed(range(3))]
    elif face == 'R':
        adj = ['U', 'B', 'D', 'F']
        idx = [(i, 2) for i in range(3)], [(i, 0) for i in reversed(range(3))], [(i, 2) for i in reversed(range(3))], [(i, 2) for i in range(3)]
    else:
        return
    if face in ['U', 'D']:
        strips = [ [cube[s][i][j] for i,j in idx] for s in adj ]
        if not clockwise: strips = strips[::-1]
        strips = strips[-1:] + strips[:-1] if clockwise else strips[1:] + strips[:1]
        for s, strip in zip(adj, strips):
            for (i,j), val in zip(idx, strip):
                cube[s][i][j] = val
    else:
        strips = []
        for s, ix in zip(adj, idx):
            strips.append([cube[s][i][j] for i,j in ix])
        if not clockwise: strips = strips[::-1]
        strips = strips[-1:] + strips[:-1] if clockwise else strips[1:] + strips[:1]
        for s, ix, strip in zip(adj, idx, strips):
            for (i,j), val in zip(ix, strip):
                cube[s][i][j] = val
def is_solved(cube):
    return all(all(cell == row[0] for cell in row) for face in cube.values() for row in face)
def print_cube(cube):
    for face in ['U', 'D', 'F', 'B', 'L', 'R']:
        print(f"{face} : {cube[face]}")
    print()
def main():
    cube = create_solved_cube()
    original = create_solved_cube()
    moves = input("Enter scramble moves separated by space (e.g., R U L R'): ").strip().split()
    for m in moves:
        move(cube, m)
    print("\nScrambled Cube:")
    print_cube(cube)
    for m in reversed(moves):
        rev = m if len(m) == 1 else m[0]
        rev = rev if len(m) == 2 else rev + "'"
        move(cube, rev)
    print("Solved Cube:")
    print_cube(cube)
if __name__ == "__main__":
    main()