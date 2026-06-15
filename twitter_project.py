users = {}
posts = []
post_id = 1

def create_user():
    username = input("what is the username?")
    bio = input("what is the bio?")
    user = {"bio": bio, "followers": 0}
    users[username] = user

def write_post():
    global post_id
    username = input("who is posting?")
    text = input("what do you want to say?")
    post = {"id": post_id, "user": username, "text": text, "likes": 0}
    posts.append(post)
    post_id += 1

def view_feed():
    for post in posts:
        print(post["user"])
        print(post["text"])
        print(post["likes"], "likes")

def like_post():
    post_id_to_like = input("what is the post id you want to like?")
    for post in posts:
        if post["id"] == int(post_id_to_like):
            post["likes"] += 1

def edit_your_bio():
    username = input("what is the username?")
    bio = input("what is the bio?")
    users[username]["bio"] = bio

def show_bio():
    username = input("what is the username?")
    print(users[username]["bio"])

def show_most_liked():
    most_liked_post = posts[0]
    for post in posts:
        if post["likes"] > most_liked_post["likes"]:
            most_liked_post = post
    print(most_liked_post["user"])
    print(most_liked_post["text"])
    print(most_liked_post["likes"], "likes")

while True:
    print("1. create a user")
    print("2. write a post")
    print("3. view the feed")
    print("4. like a post")
    print("5. stop")
    print("6. edit your bio")
    print("7. show your bio")
    print("8. show post with most likes")
    answer = input("what do you want to do?")
    if answer == "1":
        create_user()
    elif answer == "2":
        write_post()
    elif answer == "3":
        view_feed()
    elif answer == "4":
        like_post()
    elif answer == "5":
        print("goodbye, have a nice day!")
        break 
    elif answer == "6":
        edit_your_bio()
    elif answer == "7":
        show_bio()
    elif answer == "8":
        show_most_liked()

