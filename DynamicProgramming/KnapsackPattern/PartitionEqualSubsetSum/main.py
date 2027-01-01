import PartitionEqualSubsetSumAlgo

if __name__ == '__main__':
    while True:
        choice = input("Enter 'recu' or 'memo' or 'tab' choice in Partition Equal Subset Sum or 'exit' to stop: ").strip().lower()
        if choice == 'exit':
            break
        if choice not in ['recu', 'memo', 'tab']:
            print("Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.\n")
            continue
        try:
            numbers = list(map(int, input("Enter the numbers (space-separated): ").split()))
        except ValueError:
            print("Please enter valid integers.\n")
            continue
        if any(number < 0 for number in numbers):
            print("Please enter non-negative integers.\n")
            continue
        if choice == 'recu':
            result = PartitionEqualSubsetSumAlgo.can_partition_recursive(numbers)
        elif choice == 'memo':
            result = PartitionEqualSubsetSumAlgo.can_partition_memo(numbers)
        else:
            result = PartitionEqualSubsetSumAlgo.can_partition_tab(numbers)
        print(f"Can the numbers be split into two equal halves? {'Yes' if result else 'No'}\n")
