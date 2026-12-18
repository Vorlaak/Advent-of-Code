def get_input() :
    # return("example.txt")
    return("input.txt")

def get_trees(text):
    trees = []
    lin = 0
    with open(text) as file:
        for line in file:
            col = 0
            for col, pos in enumerate(line):
                if pos == "#":
                    trees.append((lin, col))
            lin += 1
    return trees

def add_square(tree_1, tree_2, trees, squares):
    dist_1, dist_2 = tree_2[0] - tree_1[0], tree_2[1] - tree_1[1]
    tree_3 = (tree_2[0] + dist_2, tree_2[1] - dist_1)
    tree_4 = (tree_3[0] - dist_1, tree_3[1] - dist_2)
    if tree_3 in trees and tree_4 in trees:
        square = sorted([tree_1, tree_2, tree_3, tree_4])
        if square not in squares:
            squares.append(square)
    return squares

def main() :
    textfile = get_input()
    trees = get_trees(textfile)
    squares = []
    for ind, tree in enumerate(trees[:-1]):
        for ind_2, tree_2 in enumerate(trees[ind+1:]):
            squares = add_square(tree, tree_2, trees, squares)
    print(len(squares))

if __name__=="__main__":
    main()