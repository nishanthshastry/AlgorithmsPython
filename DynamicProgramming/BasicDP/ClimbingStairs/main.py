import ClimbingStairsAlgo

if __name__ == '__main__':
    while True:
        choice = input("Enter 'recu' or 'memo' or 'tab' choice in Climbing Stairs or 'exit' to stop: ").strip().lower()
        if choice == 'exit':
            break
        if choice not in ['recu', 'memo', 'tab']:
            print("Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.\n")
            continue
        try:
            n = int(input("Enter the number of stairs: "))
        except ValueError:
            print("Please enter a valid integer.\n")
            continue
        if n < 0:
            print("Please enter a non-negative integer.\n")
            continue
        if choice == 'recu':
            result = ClimbingStairsAlgo.climb_recursive(n)
        elif choice == 'memo':
            result = ClimbingStairsAlgo.climb_memo(n)
        else:
            result = ClimbingStairsAlgo.climb_tab(n)
        print(f"Number of ways to climb {n} stairs = {result}\n")
