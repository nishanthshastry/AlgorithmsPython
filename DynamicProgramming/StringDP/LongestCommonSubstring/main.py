import LongestCommonSubstringAlgo

if __name__ == '__main__':
    while True:
        choice = input("Enter 'recu' or 'memo' or 'tab' choice in Longest Common Substring or 'exit' to stop: ").strip().lower()
        if choice == 'exit':
            break
        if choice not in ['recu', 'memo', 'tab']:
            print("Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.\n")
            continue
        first = input("Enter the first string: ")
        second = input("Enter the second string: ")
        if choice == 'recu':
            result = LongestCommonSubstringAlgo.substring_recursive(first, second)
        elif choice == 'memo':
            result = LongestCommonSubstringAlgo.substring_memo(first, second)
        else:
            result = LongestCommonSubstringAlgo.substring_tab(first, second)
        print(f"Length of the longest common substring = {result}\n")
