start_state = 0
states = {0, 1, 2, 3, 4}
accept_state = {3, 4}

transitions = {
    (0, "a") : {1, 2},
    (1, "b") : {3},
    (2, "c") : {4}
}

def move(current_state, symbol):
    next_state = set()

    for state in current_state:
        if (state, symbol) in transitions :
            next_state.update(transitions[(state, symbol)])

    return next_state

def simulate():
    alphabets = input("Enter the String: ")
    current_state = {start_state}


    for symbol in alphabets:
        current_state = move(current_state, symbol)

    print("Current State:", current_state)

    S = current_state & accept_state
    if len(S) == 0:
        return False
    else:
        return True

Result = simulate()

print("States:", states)
print("Start state:", start_state)
print("Accept State:", accept_state)
print("Transitions:", transitions)
print("Result:", Result)