def get_input() :
    # return("example.txt")
    return("input.txt")

def get_barcodes(text):
    barcodes = []
    with open(text) as file:
        for line in file:
            barcodes.append(line[:-1])
    return barcodes

def check(instr, barcode):
    ind_instr, ind_barcode = 0, 0
    while ind_barcode < len(barcode):
        if instr[ind_instr] != barcode[ind_barcode] and barcode[ind_barcode] != '?':
            return False
        ind_barcode += 1
        ind_instr +=1
        if ind_instr == len(instr):
            ind_instr = 0
    return True

def opti(barcode):
    length = 0
    flag = True
    while flag:
        length += 1
        instr = [0] * length
        while 0 in instr:
            ind_instr = 0
            while instr[ind_instr] != 0:
                ind_instr += 1
            ind_bar = ind_instr
            while ind_bar < len(barcode) and barcode[ind_bar] == '?':
                ind_bar += length
            if ind_bar >= len(barcode):
                instr[ind_instr] = '?'
            else:
                instr[ind_instr] = barcode[ind_bar]
        if check(instr, barcode):
            flag = False
    return length

def flatten(lis):
    new = []
    for l in lis:
        for c in l:
            new.append(c)
    return ''.join(new)

def main() :
    textfile = get_input()
    barcodes = get_barcodes(textfile)
    barcode = flatten(barcodes)
    print(opti(barcode))

if __name__=="__main__":
    main()