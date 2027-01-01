import SubsetSumAlgo

if __name__ == '__main__':
    while True:
        choice = input("Enter 'recu' or 'memo' or 'tab' choice in Subset Sum or 'exit' to stop: ").strip().lower()
        if choice == 'exit':
            break
        if choice not in ['recu', 'memo', 'tab']:
            print("Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.\n")
            continue
        try:
            numbers = list(map(int, input("Enter the numbers (space-separated): ").split()))
            target = int(input("Enter the target sum: "))
        except ValueError:
            print("Please enter valid integers.\n")
            continue
        if target < 0 or any(number < 0 for number in numbers):
            print("Please enter non-negative integers.\n")
            continue
        if choice == 'recu':
            result = SubsetSumAlgo.subset_sum_recursive(numbers, target)
        elif choice == 'memo':
            result = SubsetSumAlgo.subset_sum_memo(numbers, target)
        else:
            result = SubsetSumAlgo.subset_sum_tab(numbers, target)
        print(f"Can a subset add up to {target}? {'Yes' if result else 'No'}\n")
