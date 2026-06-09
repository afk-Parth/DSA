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
    if not cards:
        return -1

    low = 0
    high = len(cards) - 1

    print("cards", cards, "querry", querry)

    # Binary search on a list sorted in descending order.
    while low <= high:
        mid = (low + high) // 2
        if cards[mid] == querry:
            # find leftmost occurrence
            while mid > 0 and cards[mid - 1] == querry:
                mid -= 1
            return mid
        elif cards[mid] > querry:
            # middle value is greater than query -> move right in descending list
            low = mid + 1
        else:
            high = mid - 1

    return -1
    
def test_case(test):
    case = 0

    while case < len(test):
        print( locate_cards(
            test[case][" input"][" cards"],
            test[case][" input"][" querry"])== test[case][" output"]
        )

        case += 1


test_case(test)