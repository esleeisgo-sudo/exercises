num_trials=0
num_hits=11
tree_health=10
while num_trials<num_hits:
    if tree_health==0:
        print("no tree to hit.")
    num_trials+=1
    tree_health=tree_health-1 if tree_health>0 else 0
    print(f'number of trials={num_trials} | tree_health={tree_health}')
    if tree_health==0:
        print('Tree is down.')
    print('-----')