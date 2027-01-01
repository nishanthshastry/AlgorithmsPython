import ZeroOneKnapsackAlgo

if __name__ == '__main__':
    while True:
        choice = input("Enter 'recu' or 'memo' or 'tab' choice in 0/1 Knapsack or 'exit' to stop: ").strip().lower()
        if choice == 'exit':
            break
        if choice not in ['recu', 'memo', 'tab']:
            print("Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.\n")
            continue
        try:
            weights = list(map(int, input("Enter the weight of each item (space-separated): ").split()))
            values = list(map(int, input("Enter the value of each item (space-separated): ").split()))
            capacity = int(input("Enter the capacity of the knapsack: "))
        except ValueError:
            print("Please enter valid integers.\n")
            continue
        if len(weights) != len(values):
            print("Please enter the same number of weights and values.\n")
            continue
        if capacity < 0 or any(x < 0 for x in weights + values):
            print("Please enter non-negative integers.\n")
            continue
        if choice == 'recu':
            result = ZeroOneKnapsackAlgo.knapsack_recursive(weights, values, capacity)
        elif choice == 'memo':
            result = ZeroOneKnapsackAlgo.knapsack_memo(weights, values, capacity)
        else:
            result = ZeroOneKnapsackAlgo.knapsack_tab(weights, values, capacity)
        print(f"Maximum value = {result}\n")
