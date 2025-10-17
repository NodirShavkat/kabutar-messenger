# views.py
from utils import load,save,generate_user_id # generate_chat_id
from models import User,Chats,Message

current_user = None

def register(username,password):
    users = load('users.json')
    
    if (not (username and password)) or (username == 'Username...' and password=='Password...'):
        return 'Enter username and password'
    
    for user in users.values():
        if user['username'] == username:
            return 'User already exsits'
        
    user = User(username,password)
    user.user_id = generate_user_id(users)
    users[user.username] = user.__dict__
    save(users,'users.json')
    return 'User successfully created'

def get_contacts():
    return current_user["contacts"]

def login(username, password):
    users = load('users.json')
    global current_user

    for user in users.values():
        if user['username'] == username and user['password'] == password:
            current_user = user
            return f'User successfully logged in', get_contacts()
    
    return 'User not found', []


def add_contact(other_username):
    users = load('users.json')
    
    global current_user
    
    if not current_user:
        print('You must be login')
        return
    
    if other_username not in users:
        return f'This {other_username} not exists in your APP'
         
    if other_username in current_user["contacts"]:
        return f'This {other_username} already exists'
    
    current_user["contacts"].append(other_username)
    users[current_user['username']] = current_user
    save(users,'users.json')
    return 'Successfulyy added contact'


def create_chat(other_username):
    users = load('users.json')
    chats = load('chats.json')
    global current_user
    
    if not current_user:
        return 'You must be login'
    
    if other_username not in users:
        return f'This {other_username} not exists in your APP'
      
    chat_id = "_".join(sorted([current_user['username'], other_username]))
    
    if chat_id in chats:
        return f"This {chat_id} already exists"
        
    connect_user = [current_user["username"],other_username]
    
    chat = Chats(chat_id=chat_id, users=connect_user)
    chats[chat_id] = chat.__dict__
    save(chats,'chats.json')
    return f'Chat succesfully created with {other_username}'
    
    
def send_message(other_username, sender_message):
    users = load('users.json')
    chats = load('chats.json')

    global current_user
    
    if not current_user:
        return 'You must be login'
        
    if other_username not in users:
        return f'This {other_username} not exists in your APP' 
    
    chat_id = "_".join(sorted([current_user['username'], other_username]))
   
    if chat_id not in chats:
        return "Chat not found"
    
    message = Message(
        sender_id = current_user['username'],
        receiver_id = other_username,
        message = sender_message
    )
    chats[chat_id]["messages"].append(message.__dict__)
    
    save(chats,'chats.json')
    return sender_message
    

def read_chat(other_username):
    users = load('users.json')
    chats = load('chats.json')
    
    global current_user
    
    if not current_user:
        print('You must be login')
        return
    
    
    if other_username not in users:
        print(f'This {other_username} not exists in your APP')
        return 
    
    chat_id = "_".join(sorted([current_user['username'], other_username]))
    
    if chat_id not in chats:
        return "Chat not found"
    
    chat = chats[chat_id]
    
    return chat["messages"]
    
    
    
    
    
    
    

        
    



# while True:
#     choice = input('enter your choice : ')
#     if choice == '1':
#         # register
#         username = input('username : ')
#         password = input('password : ')
#         response = register(username,password)
#         print(response)
    
#     elif choice == '2':
#         #login
#         username = input('username : ')
#         password = input('password : ')
#         response = login(username,password)
#         print(response)
        
#     elif choice == '3':
#         # add contact
#         other_username = input('add new user for your contact : ')
#         response = add_contact(other_username)
#         print(response)
        
#     elif choice == '4':
#         #create_chat
#         other_username = input('other username : ')
#         response = create_chat(other_username)
#         print(response)
    
#     elif choice == '5':
#         # send message
#         other_username = input('other username : ')
#         response = send_message(other_username)
#         print(response)
        
#     elif choice == "6":
#         # read chat
#         other_username = input('other username : ')
#         response = read_chat(other_username)
#         print(response)
        
#     elif choice == 'q':
#         break
     