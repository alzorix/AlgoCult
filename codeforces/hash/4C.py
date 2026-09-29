import sys

data = sys.stdin.read().split()
n = int(data[0])
users_history = {}
ansewers = []
for nickname in data[1:n+1]:

    if nickname in users_history:
        users_history[nickname]+=1
        ansewers.append(nickname +str(users_history[nickname]))
    else:
        users_history[nickname] =0
        ansewers.append("OK")
print(" ".join(ansewers))

