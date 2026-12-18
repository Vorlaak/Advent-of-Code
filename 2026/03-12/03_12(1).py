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

def is_square(tree_1, tree_2, trees):
    dist = tree_2[1] - tree_1[1]
    if ((tree_1[0] + dist, tree_1[1]) in trees) and ((tree_2[0] + dist, tree_2[1]) in trees):
        return 1
    return 0

def main() :
    textfile = get_input()
    trees = get_trees(textfile)
    num_trees = 0
    for ind, tree in enumerate(trees):
        if ind != len(trees):
            i = ind + 1
            if i < len(trees):
                tree_2 = trees[i]
            else:
                tree_2 = (tree[0]+1, tree[1])
            while tree_2[0] == tree[0]:
                num_trees += is_square(tree, tree_2, trees)
                i += 1
                if i < len(trees):
                    tree_2 = trees[i]
                else:
                    tree_2 = (tree[0]+1, tree[1])
    print(num_trees)

if __name__=="__main__":
    main()