def solve_cryptarithmetic():
    letters = ['T', 'W', 'O', 'F', 'U', 'R']
    domain = list(range(10))
    
    def backtrack(assignment):
        # Base Case: All variables assigned
        if len(assignment) == len(letters):
            t, w, o = assignment['T'], assignment['W'], assignment['O']
            f, u, r = assignment['F'], assignment['U'], assignment['R']
            
            # Constraint: Leading digits cannot be zero
            if t == 0 or f == 0: 
                return None
                
            # Constraint: Equation validation
            two = t * 100 + w * 10 + o
            four = f * 1000 + o * 100 + u * 10 + r
            if 2 * two == four:
                return assignment
            return None
            
        # Recursive Step
        unassigned_vars = [v for v in letters if v not in assignment]
        var = unassigned_vars[0]
        
        for val in domain:
            # Constraint: AllDiff (no two letters have the same number)
            if val not in assignment.values():
                assignment[var] = val
                result = backtrack(assignment)
                if result: 
                    return result
                del assignment[var] # Backtrack
        return None

    solution = backtrack({})
    print("--- Cryptarithmetic (TWO + TWO = FOUR) Solution ---")
    if solution:
        for letter, digit in solution.items():
            print(f"{letter} = {digit}")
            
        t, w, o = solution['T'], solution['W'], solution['O']
        f, u, r = solution['F'], solution['U'], solution['R']
        print(f"\nEquation: {t}{w}{o} + {t}{w}{o} = {f}{o}{u}{r}")
    else:
        print("No solution found.")

if __name__ == "__main__":
    solve_cryptarithmetic()
