import os
print("888666444's Music Webside - Control Shell")
while True:
    cmd = input(">>>")
    if cmd == "exit" or cmd == "quit":
        break
    elif cmd == "help":
        print("exit, update ,newartist ,newmusic ,help")
    elif cmd == "update":
        os.system("python ./updateArtistList.py")
    elif cmd=="newartist":
        os.system("python ./newArtist.py")
    elif cmd=="newmusic":
        os.system("python ./newMusic.py") #a bad error,so I'll use sudo.I think it can do
    else:
        print("command not found")
