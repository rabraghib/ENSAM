def format_usernames(noms: list[str]):
    usernames = []
    for nom in noms:
        username =nom.lower().replace(' ', '_')
        if not username.startswith('user_'):
            username = 'user_' + username
        usernames.append(username)

    return usernames

names = ["John Doe", "user_alice", "BOB SMITH"]
print(format_usernames(names))