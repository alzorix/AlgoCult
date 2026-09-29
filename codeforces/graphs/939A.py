flights = int(input())
lovers = input().split()

data = dict()

for i in range(flights):
    try:
        data[str(i+1)] = lovers[i]
    except IndexError:
        pass


def tringle_detect(data:dict):
    for someone_flight in data.keys():
        if someone_flight ==  data[data[data[someone_flight]]]:
            print("YES")
            exit(0)
    print("NO")

tringle_detect(data)