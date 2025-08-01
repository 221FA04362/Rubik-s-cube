# rubiks_cube.py

import copy

# Define cube face names
faces = ['U', 'D', 'F', 'B', 'L', 'R']

# Clockwise rotation of a face matrix
def rotate_face(face):
    return [list(row) for row in zip(*face[::-1])]

# Counter-clockwise rotation of a face matrix
def rotate_face_ccw(face):
    return rotate_face(rotate_face(rotate_face(face)))

class RubiksCube:
    def __init__(self):  # ✅ Fixed constructor
        self.faces = {
            'U': [['W']*3 for _ in range(3)],
            'D': [['Y']*3 for _ in range(3)],
            'F': [['G']*3 for _ in range(3)],
            'B': [['B']*3 for _ in range(3)],
            'L': [['O']*3 for _ in range(3)],
            'R': [['R']*3 for _ in range(3)],
        }

    def rotate(self, move):
        f = self.faces
        turns = 1 if "'" not in move else 3
        face = move[0]

        for _ in range(turns):
            if face == 'U':
                f['U'] = rotate_face(f['U'])
                f['F'][0], f['R'][0], f['B'][0], f['L'][0] = f['R'][0], f['B'][0], f['L'][0], f['F'][0]
            elif face == 'D':
                f['D'] = rotate_face(f['D'])
                f['F'][2], f['L'][2], f['B'][2], f['R'][2] = f['L'][2], f['B'][2], f['R'][2], f['F'][2]
            elif face == 'F':
                f['F'] = rotate_face(f['F'])
                for i in range(3):
                    f['U'][2][i], f['R'][i][0], f['D'][0][2-i], f['L'][2-i][2] = f['L'][2-i][2], f['U'][2][i], f['R'][i][0], f['D'][0][2-i]
            elif face == 'B':
                f['B'] = rotate_face(f['B'])
                for i in range(3):
                    f['U'][0][i], f['L'][2-i][0], f['D'][2][2-i], f['R'][i][2] = f['R'][i][2], f['U'][0][i], f['L'][2-i][0], f['D'][2][2-i]
            elif face == 'L':
                f['L'] = rotate_face(f['L'])
                for i in range(3):
                    f['U'][i][0], f['F'][i][0], f['D'][i][0], f['B'][2-i][2] = f['B'][2-i][2], f['U'][i][0], f['F'][i][0], f['D'][i][0]
            elif face == 'R':
                f['R'] = rotate_face(f['R'])
                for i in range(3):
                    f['U'][i][2], f['B'][2-i][0], f['D'][i][2], f['F'][i][2] = f['F'][i][2], f['U'][i][2], f['B'][2-i][0], f['D'][i][2]

    def apply_moves(self, moves):
        for move in moves:
            self.rotate(move)

    def is_solved(self):
        return all(all(cell == row[0] for cell in row) for face in self.faces.values() for row in face)

    def print_cube(self):
        for face in faces:
            print(f"{face} face:")
            for row in self.faces[face]:
                print(" ".join(row))
            print()

# Get inverse of a move sequence
def inverse_moves(moves):
    return [m[:-1] if "'" in m else m + "'" for m in moves[::-1]]

# Example usage
if __name__ == "__main__":
    cube = RubiksCube()
    print("✅ Initial Solved Cube:")
    cube.print_cube()

    # User-defined scramble
    scramble = ['F', "U'", 'L', "R'", 'B', "D'", 'F', "L'", 'U', 'R']
    print("🔀 Scrambling with:", scramble)
    cube.apply_moves(scramble)
    print("🔄 Scrambled Cube State:")
    cube.print_cube()

    solution = inverse_moves(scramble)
    print("🧩 Applying solution moves:", solution)
    cube.apply_moves(solution)

    print("✅ After Solving:")
    cube.print_cube()
    print("✅ Cube Solved:", cube.is_solved())
