# Q3. Execute multiple tasks

# Create three functions:
# - download_file() – prints Downloading file.
# - play_music() – prints Playing music.
# - send_email() – prints Sending email.
# Execute all three functions using separate threads.


from threading import Thread , current_thread

def download_file():
    print("Downloading File",current_thread().name)

def play_music():
    print("Play Music",current_thread().name)


def send_email():
    print("Sending Mail",current_thread().name)


t1 = Thread(target=download_file)    
t2 = Thread(target=play_music)
t3 = Thread(target=send_email)

t1.name="T1 "
t2.name="T2 "
t3.name ="T3 "

t1.start()
t2.start()
t3.start()