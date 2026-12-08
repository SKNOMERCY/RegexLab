start_state = 0
states = {0, 1, 2, 3}
accept_state = {3}

transitions = {
    (0, "a") : {1},
    (1, "ε") : {2},
    (2, "b") : {3}
}

def epsilon_closure(states):
    closure_set = set()
    closure_set = closure_set.union(states)

    visited_set = set()

    for state in states:
        visited_set.add(state)
        if (state, "ε") in transitions:
            closure_set = closure_set.union(transitions[(state, "ε")])

    unvisited_set = closure_set.difference(visited_set)

    while len(unvisited_set) != 0:
        current = unvisited_set.pop()
        visited_set.add(current)
        if (current, "ε") in transitions:
            closure_set = closure_set.union(transitions[(current, "ε")])
            unvisited_set = unvisited_set.union(transitions[(current, "ε")].difference(visited_set))

    return closure_set

def move(current_state, symbol):
    next_state = set()

    for state in current_state:
        if (state, symbol) in transitions :
            next_state.update(transitions[(state, symbol)])

    return next_state

def simulate():
    alphabets = input("Enter the String: ")
    current_state = epsilon_closure({start_state})

    for symbol in alphabets:
        current_state = move(current_state, symbol)
        current_state = epsilon_closure(current_state)

    print("Current State:", current_state)

    S = current_state & accept_state
    if len(S) == 0:
        return False
    else:
        return True

Result = simulate()

print("E-Closure of Start State:",epsilon_closure({start_state}))
print("States:", states)
print("Start state:", start_state)
print("Accept State:", accept_state)
#print("Transitions:", transitions)

if Result:
    print("Result: Accept")
else:
    print("Result: Reject")