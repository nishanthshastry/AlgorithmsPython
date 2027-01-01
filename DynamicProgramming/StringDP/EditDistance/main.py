import EditDistanceAlgo

if __name__ == '__main__':
    while True:
        choice = input("Enter 'recu' or 'memo' or 'tab' choice in Edit Distance or 'exit' to stop: ").strip().lower()
        if choice == 'exit':
            break
        if choice not in ['recu', 'memo', 'tab']:
            print("Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.\n")
            continue
        first = input("Enter the first string: ")
        second = input("Enter the second string: ")
        if choice == 'recu':
            result = EditDistanceAlgo.edit_recursive(first, second)
        elif choice == 'memo':
            result = EditDistanceAlgo.edit_memo(first, second)
        else:
            result = EditDistanceAlgo.edit_tab(first, second)
        print(f"Edit distance = {result}\n")
