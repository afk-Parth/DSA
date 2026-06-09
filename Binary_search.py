#BINARY SEARCH
#Unfinished
test = []

test.append({
    " input": {
        " cards": [13, 11, 10, 7, 4, 3, 1, 0],
        " querry": 1
    },
    " output": 6
})

test.append({
    " input": {
        " cards": [4],
        " querry": 4
    },
    " output": 0
})

test.append({
    " input": {
        " cards": [],
        " querry": 4
    },
    " output": -1
})
test.append({
    " input": {
        " cards": [4, 4, 4, 4, 4, 3, 1, 0],
        " querry": 4
    },
    " output": 0
})


def locate_cards(cards, querry):
    low = 0
    high = len(cards)-1
    position = (low + high)//2

    print("cards", cards, "querry", querry)

    while low<=high:
        if cards[position] == querry:
            position = is_final(cards,querry,position)
            print("position:", position)
            return position
        elif cards[position] > querry:
            low = position + 1
        else :
            high = position - 1
        position = (low + high)//2    
    return -1

def is_final(cards,querry,position):
    while position > 0:
        if (cards[position-1] == querry)== True:
            position-=1
        else: break    
    return position
    
def test_case(test):
    case = 0

    while case < len(test):
        print( locate_cards(
            test[case][" input"][" cards"],
            test[case][" input"][" querry"])== test[case][" output"]
        )

        case += 1


test_case(test)