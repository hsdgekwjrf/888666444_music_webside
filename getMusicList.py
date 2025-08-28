import os
os.chdir("./music")
artists = os.listdir("./")
for artist in artists:
    print("Artist:"+artist)
    musics = os.listdir("./"+artist+"/music/")
    for music in musics:
        print("    "+music)