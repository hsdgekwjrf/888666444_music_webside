import os
print("888666444's Music Webside - Control Shell")
while True:
    cmd = input(">>>")
    if cmd == "exit" or cmd == "quit":
        break
    elif cmd == "help":
        print("exit, update ,newartist ,newmusic ,build ,help ,getmusiclist ,updhtml")
    elif cmd == "update":
        os.system("python ./updateArtistList.py")
    elif cmd=="newartist":
        os.system("python ./newArtist.py")
    elif cmd=="newmusic":
        os.system("python ./newMusic.py")
    elif cmd=="build":
        os.system("python ./build0example.py")
        os.system("python ./updateArtistList.py")
    elif cmd=="getmusiclist":
        os.system("python ./getMusicList.py")
    elif cmd=="updhtml":
        os.system("python ./updhtml.py")
    elif cmd=="\n" or cmd=="":
        pass
    else:
        print("command not found")
