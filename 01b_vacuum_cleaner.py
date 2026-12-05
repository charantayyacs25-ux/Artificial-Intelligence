# Reference: https://github.com/rakshithardy/AI
def simple_reflex_agent(room,status):
    if status[room]=='Dirty':
        print('Action: SUCK')
        status[room]='Clean'
    elif room=='A':
        print('Action: MOVE RIGHT')
        room='B'
    else:
        print('Action: MOVE LEFT')
        room='A'
    return room
def goal_based_agent(room,status):
    if all(s=='Clean' for s in status.values()):
        print('Goal achieved!')
        return room
    return simple_reflex_agent(room,status)
def run(goal=False):
    status={r:input(f'Enter Room {r} status (Dirty/Clean): ') for r in ('A','B')}
    room=input('Enter starting room (A/B): ')
    if goal:
        while any(s!='Clean' for s in status.values()):
            room=goal_based_agent(room,status)
        print('Goal achieved!')
    else:
        for _ in range(4):
            room=simple_reflex_agent(room,status)
            print('Status:',status)
run()
run(True)
