"""

Part I

Maybe greedily choose the solution? Start with A, keep continuing unless
we can find a way to create the smallest string possible that will
be sufficient enough.

Maybe break it down into two steps?

1. Fill in any missing blanks
2. Actually determine the shortest string that can represent the barcode.

Could there just be a direct cost formula without needing to fill in the blanks or anything?
Could try to fill in the blanks and then backtrack potentially?

It could be worthwhile looking at differences between letters and whether they have odd or even
question marks between them.

How about this. Take the string, split it in half. See if you can transplant the second string
to the first string. Since we're trying to make the smallest possible string to represent the
entire string, this makes sense.

Maybe separate the two stagses for now. Out of simplicity that seems to work.

1. Count the # of unique letters. If it's just one, then we can just make the entire
string just one letter and let it be represented by 1 letter for the short form.

Can I break it down to odd and even cases of letters between each other?

v??b?? (vbvbvb) (short form: vb) vs. ?v?g? (gvggv) (short form: gvg)

What if I just tried to create the mask first and then see if it fits and then adjust if so.

I don't think I ever need to use different letters other than the ones currently present.
Especially for ? positions since hypothetically any letter would work.

Maybe look at odd and even length case?

Could I increment from the lowest (1) minimum instruction and see if that works?

"""

def part_one():
    total_instructions = 0
    with open("../../inputs/four/input.txt", "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            
            for k in range(1, len(line) + 1):
                positions = {} # num -> element
                invalid_k = False
                for index, letter in enumerate(line):
                    if letter == "?":
                        continue

                    if index % k not in positions:
                        positions[index % k] = letter
                    else:
                        if positions[index % k] != letter:
                            invalid_k = True
                            break

                if not invalid_k:
                    total_instructions += k
                    break

    print(total_instructions)

def part_two():
    total_instructions = 0

    with open("../../inputs/four/input.txt", "r", encoding="utf-8") as file:
        full_line = ""
        
        for line in file:
            line = line.strip()
            full_line += line

        for k in range(1, len(full_line) + 1):
            positions = {} # num -> element
            invalid_k = False
            for index, letter in enumerate(full_line):
                if letter == "?":
                    continue

                if index % k not in positions:
                    positions[index % k] = letter
                else:
                    if positions[index % k] != letter:
                        invalid_k = True
                        break

            if not invalid_k:
                total_instructions += k
                break

    print(total_instructions)

part_one()
part_two()