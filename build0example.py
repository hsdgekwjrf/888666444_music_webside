import os
file_0example=open("./upd.py","r")
try:
	os.mkdir("music")
except FileExistsError:
	pass
os.chdir("./music")
os.mkdir("0example")
os.chdir("./0example")
file = open("./upd.py","w")
file.write(file_0example.read())
file_0example.close()
file.close()