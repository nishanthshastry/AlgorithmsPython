import PalindromePartitioningAlgo

if __name__ == '__main__':
    while True:
        choice = input("Enter 'recu' or 'memo' or 'tab' choice in Palindrome Partitioning or 'exit' to stop: ").strip().lower()
        if choice == 'exit':
            break
        if choice not in ['recu', 'memo', 'tab']:
            print("Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.\n")
            continue
        text = input("Enter the string: ")
        if choice == 'recu':
            result = PalindromePartitioningAlgo.cuts_recursive(text)
        elif choice == 'memo':
            result = PalindromePartitioningAlgo.cuts_memo(text)
        else:
            result = PalindromePartitioningAlgo.cuts_tab(text)
        print(f"Minimum number of cuts = {result}\n")
