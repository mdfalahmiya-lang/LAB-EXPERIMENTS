# Map Colouring using CSP
# To colour the regions of a map with 3 colours so that no two neighbouring regions have the same colour, by treating it as a Constraint Satisfaction Problem (CSP).

def is_safe(region, color, assign):
    return all(assign.get(n) != color for n in neighbors[region])

def solve(assign):
    if len(assign) == len(neighbors):
        return assign
    region = next(r for r in neighbors if r not in assign)
    for c in colors:
        if is_safe(region, c, assign):
            assign[region] = c
            if solve(assign):
                return assign
            del assign[region]
    return None

if __name__ == "__main__":
    neighbors = {'WA':['NT','SA'], 'NT':['WA','SA','Q'], 'SA':['WA','NT','Q','NSW','V'],
                 'Q':['NT','SA','NSW'], 'NSW':['Q','SA','V'], 'V':['SA','NSW'], 'T':[]}
    colors = ['Red', 'Green', 'Blue']



    result = solve({})
    print('Map colouring solution (Australia):')
    for region, color in result.items():
        print(f'  {region:3} -> {color}')
