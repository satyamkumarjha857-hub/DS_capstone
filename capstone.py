# -------- SOCIAL CONNECT NETWORK --------

from collections import defaultdict, deque

# -------- DATA STORAGE --------
profiles = {}                 # users ka profile data
connections = defaultdict(list)   # friendship network


# -------- NEW USER CREATE --------
def create_user(username, hobbies):
    profiles[username] = {
        "username": username,
        "hobbies": hobbies
    }


# -------- CONNECT USERS --------
def connect_people(p1, p2):
    connections[p1].append(p2)
    connections[p2].append(p1)


# -------- REMOVE CONNECTION --------
def disconnect_people(p1, p2):
    if p2 in connections[p1]:
        connections[p1].remove(p2)

    if p1 in connections[p2]:
        connections[p2].remove(p1)


# -------- DISPLAY PROFILE --------
def display_user(username):
    print(f"\nProfile Name : {username}")
    print("Hobbies      :", ", ".join(profiles[username]["hobbies"]))
    print("Connections   :", ", ".join(connections[username]))


# -------- SHORTEST CONNECTION PATH (BFS) --------
def shortest_path(source, destination):

    q = deque([source])
    visited = {source}
    previous = {}

    while q:
        current = q.popleft()

        if current == destination:
            break

        for friend in connections[current]:

            if friend not in visited:
                visited.add(friend)
                previous[friend] = current
                q.append(friend)

    # -------- PATH TRACE --------
    route = []
    node = destination

    while node != source:
        route.append(node)
        node = previous[node]

    route.append(source)
    route.reverse()

    print("\nConnection Path :", " -> ".join(route))


# -------- DFS SEARCH --------
def dfs_helper(node, visited, limit):

    if limit < 0:
        return

    visited.add(node)
    print(node, end=" ")

    for friend in connections[node]:
        if friend not in visited:
            dfs_helper(friend, visited, limit - 1)


def depth_search(start_user, depth_limit):

    checked = set()

    print(f"\nDFS Traversal upto depth {depth_limit} :", end=" ")
    dfs_helper(start_user, checked, depth_limit)
    print()


# -------- MATCHING INTEREST SCORE --------
def interest_match(user1, user2):

    common = set(profiles[user1]["hobbies"]) & set(profiles[user2]["hobbies"])

    return len(common)


# -------- FRIEND SUGGESTION --------
def suggest_friends(username):

    suggestion_list = []

    for other in profiles:

        if other != username and other not in connections[username]:

            points = interest_match(username, other)

            suggestion_list.append((other, points))

    suggestion_list.sort(key=lambda x: x[1], reverse=True)

    print("\nSuggested Friends :")

    for person, points in suggestion_list:
        print(f"{person} ---> Matching Score = {points}")


# -------- MAIN PROGRAM --------
def run_program():

    # -------- USER CREATION --------
    create_user("Rahul", ["coding", "music"])
    create_user("Aman", ["sports", "coding"])
    create_user("Sneha", ["travel", "music"])
    create_user("Riya", ["sports", "dance"])
    create_user("Kunal", ["AI", "coding"])

    # -------- MAKE CONNECTIONS --------
    connect_people("Rahul", "Aman")
    connect_people("Rahul", "Sneha")
    connect_people("Aman", "Riya")
    connect_people("Sneha", "Kunal")

    # -------- SHOW USERS --------
    display_user("Rahul")
    display_user("Aman")
    display_user("Sneha")

    # -------- BFS FUNCTION --------
    shortest_path("Rahul", "Riya")

    # -------- DFS FUNCTION --------
    depth_search("Rahul", 2)
    depth_search("Rahul", 3)

    # -------- FRIEND RECOMMENDATION --------
    suggest_friends("Rahul")

    # -------- REMOVE FRIEND --------
    disconnect_people("Rahul", "Aman")

    print("\nAfter removing Rahul-Aman connection:")
    display_user("Rahul")


# -------- EXECUTION START --------
if __name__ == "__main__":
    run_program()