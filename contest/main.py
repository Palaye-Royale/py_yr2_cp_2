def create_phone_number(numbers: list) -> str:
        return f"({numbers[0]}{numbers[1]}{numbers[2]}) {numbers[3]}{numbers[4]}{numbers[5]}-{numbers[6]}{numbers[7]}{numbers[8]}{numbers[9]}"

def duplicate_encode(word: str) -> str:
    word = word.lower()
    result = []
    
    for char in word:
        if word.count(char) > 1:
            result.append(")")
        else:
            result.append("(")
    
    return "".join(result)

def is_valid_walk(walk: list) -> bool:
    if len(walk) != 10:
        return False
    
    north = walk.count('n')
    south = walk.count('s')
    west = walk.count('w')
    east = walk.count('e')
    
    if north == south and west == east:
        return True

    return False

def move_zeros(coll: list) -> list:
    if not coll or len(coll) == coll.count(0):
        return coll
    
    zeros = []
    not_zeros = []

    for num in coll:
        if num != 0:
            not_zeros.append(num)
        else:
            zeros.append(num)
    return not_zeros + zeros

def find_uniq(numbers: list):

    uniq_num = []
    for num in numbers:
        if num not in uniq_num:
            uniq_num.append(num)
        else: uniq_num.remove(num)

    return uniq_num[0]
        