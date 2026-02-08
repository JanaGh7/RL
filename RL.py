import math
global epsilon
epsilon = 0.000001 #abs diff
gamma = 0.99 #discount
def getmovevalue(i,move): #destination
    if move == "up":
        return i+3
    if move == "down":
        return i-3
    if move == "left":
        return i-1
    if move == "right":
        return i+1
    
def isvalid(i,move):
    if move == "up" and (i == 6 or i == 7 or i == 8):
        return False
    elif move == "down" and (i == 0 or i == 1 or i == 2):
        return False
    elif move == "left" and (i == 0 or i == 3 or i == 6):
        return False
    elif move == "right" and (i == 2 or i == 5 or i == 8):
        return False
    else:
        return True
    
def get_right_angles(move):
    if move == "up":
        return "left","right"
    elif move == "down":
        return "left","right"
    elif move == "left":
        return "up","down"
    elif move == "right":
        return "up","down"
    
def calculate_value(i,oldvalues,move):
    res = 0
    if(isvalid(i,move)):
        res = 0.8*oldvalues[getmovevalue(i,move)]
        x,y = get_right_angles(move)
        if(isvalid(i,x)):
            res += 0.1*oldvalues[getmovevalue(i,x)]
        else:
            res += 0.1*oldvalues[i] #same place
        if(isvalid(i,y)):
            res += 0.1*oldvalues[getmovevalue(i,y)]
        else:
            res += 0.1*oldvalues[i] #same place
    else:
        return False
    return round(res,2)

def getmaxandbest(up,down,right,left,reward):
        upp = reward + gamma * up
        downn = reward + gamma * down
        rightt = reward + gamma * right
        leftt = reward + gamma * left

        max = -math.inf
        if upp > max:
            max = upp
        if downn > max:
            max = downn
        if rightt > max:
            max = rightt
        if leftt > max:
            max = leftt
        
        if max == upp:
            return round(max,2), "↑"
        elif max == downn:
            return round(max,2), "↓"
        elif max == rightt:
            return round(max,2), "→"
        elif max == leftt:
            return round(max,2), "←"

def value_iteration(r):
    global epsilon
    rewards = [-1,-1,-1,-1,-1,-1,r,-1,10]
    values = [0,0,0,0,0,0,r,0,10]
    oldvalues = [0,0,0,0,0,0,r,0,10]
    policies = ["x","x","x","x","x","x","x","x","x"]
    for i in range (9):
        if i == 6 or i == 8:
            continue
        up=down=right=left= -math.inf
        up = calculate_value(i,oldvalues,"up")
        down = calculate_value(i,oldvalues,"down")
        right = calculate_value(i,oldvalues,"right")
        left = calculate_value(i,oldvalues,"left")
        temp = values[i]
        values[i], policies[i] = getmaxandbest(up,down,right,left,rewards[i])
        oldvalues[i] = temp
    while any(abs(values[j] - oldvalues[j]) > epsilon for j in range(9)):
        for i in range (9):
            if i == 6 or i == 8:
                continue
            up=down=right=left= -math.inf
            up = calculate_value(i,oldvalues,"up")
            down = calculate_value(i,oldvalues,"down")
            right = calculate_value(i,oldvalues,"right")
            left = calculate_value(i,oldvalues,"left")
            temp = values[i]
            values[i], policies[i] = getmaxandbest(up,down,right,left,rewards[i])
            oldvalues[i] = temp
    return values, policies


def policy_iteration(r):
    rewards = [-1, -1, -1, -1, -1, -1, r, -1, 10]
    values = [0, 0, 0, 0, 0, 0, r, 0, 10]
    policies = ["↑", "↑", "↑", "↑", "↑", "↑", "x", "↑", "x"]  # Start with random policy
    stable = False
    
    while not stable:
        stable = True
        for i in range(9):
            if i == 6 or i == 8: 
                continue 

            action = policies[i]
            if action == "↑": values[i] = rewards[i] + gamma * calculate_value(i, values, "up")
            elif action == "↓": values[i] = rewards[i] + gamma * calculate_value(i, values, "down")
            elif action == "→": values[i] = rewards[i] + gamma * calculate_value(i, values, "right")
            elif action == "←": values[i] = rewards[i] + gamma * calculate_value(i, values, "left")
            values[i] = round(values[i], 2)

        for i in range(9):
            if i == 6 or i == 8: 
                continue 
            up = calculate_value(i, values, "up")
            down = calculate_value(i, values, "down")
            right = calculate_value(i, values, "right")
            left = calculate_value(i, values, "left")
            
            _, best_action = getmaxandbest(up, down, right, left, rewards[i])
            
            if best_action != policies[i]: #policy still changing
                stable = False
                policies[i] = best_action
    
    return values, policies

for r in[100,3,0,-3]:
    print("for r =",r)
    values,policies = value_iteration(r)
    print("Value Iteration")
    print("Values:")
    print(values[6]," ",values[7]," ",values[8])
    print(values[3],values[4],values[5])
    print(values[0],values[1],values[2])
    print("Policies:")
    print(policies[6],policies[7],policies[8])
    print(policies[3],policies[4],policies[5])
    print(policies[0],policies[1],policies[2])
    print("")
    values,policies = policy_iteration(r)
    print("policy Iteration")
    print("Values:")
    print(values[6]," ",values[7]," ",values[8])
    print(values[3],values[4],values[5])
    print(values[0],values[1],values[2])
    print("Optimal Policies:")
    print(policies[6],policies[7],policies[8])
    print(policies[3],policies[4],policies[5])
    print(policies[0],policies[1],policies[2])
    print("__________________________________________")

print("Explanation of obtained policies")
print("For the values of r = 3, 0 and -3: The reward 10 is greater so the policy is to move towards it")
print("While for r = 100 it is greater than 10 so the policy is different and the moves are biased towards the 100")