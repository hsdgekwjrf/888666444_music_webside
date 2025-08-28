import os
import urllib
import urllib.request
lsdata = os.listdir("./music")
print("artistLists:")
for data in lsdata:
	print(data)
tmp = input("artistName:")
searched = False
s_data = "0example"
for data in lsdata:
    if data==tmp:
        searched = True
        s_data = tmp
if not searched:
    print("Error:noArtistErr")
else:
    os.chdir("./music/"+s_data+"/music")
    musicName = input("musicName:")
    os.mkdir("./"+musicName)
    os.chdir("./"+musicName)
    url = input("Checked.\nmusicFileURL:")
    urllib.request.urlretrieve(url,"./music.mp3")
    print(os.listdir("./"))