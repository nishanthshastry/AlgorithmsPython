import HouseRobberAlgo

if __name__ == '__main__':
    while True:
        choice = input("Enter 'recu' or 'memo' or 'tab' choice in House Robber or 'exit' to stop: ").strip().lower()
        if choice == 'exit':
            break
        if choice not in ['recu', 'memo', 'tab']:
            print("Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.\n")
            continue
        try:
            houses = list(map(int, input("Enter the money in each house (space-separated): ").split()))
        except ValueError:
            print("Please enter valid integers.\n")
            continue
        if any(money < 0 for money in houses):
            print("Please enter non-negative integers.\n")
            continue
        if choice == 'recu':
            result = HouseRobberAlgo.rob_recursive(houses)
        elif choice == 'memo':
            result = HouseRobberAlgo.rob_memo(houses)
        else:
            result = HouseRobberAlgo.rob_tab(houses)
        print(f"Maximum money that can be robbed = {result}\n")
