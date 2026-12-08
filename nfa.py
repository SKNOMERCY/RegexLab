start_state = 0
states = {0, 1, 2, 3, 4}
accept_state = {3, 4}

transitions = {
    (0, "ε") : {1, 2},
    (1, "ε") : {3},
    (2, "ε") : {4}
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
            if transitions[(current, "ε")] not in visited_set:
                unvisited_set = unvisited_set.union(transitions[(current, "ε")])

    return closure_set

print(epsilon_closure({0, 1}))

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
#print("Transitions:", transitions)

if Result:
    print("Result: Accept")
else:
    print("Result: Reject")