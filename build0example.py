import os
file_0example = '''
#encoding:utf-8
import os
import subprocess
script_dir = os.path.dirname(os.path.abspath(__file__)) #by robot
os.chdir(script_dir)
head = \'\'\'
<!DOCTYPE html>
<html>

<head>
	<meta charset="utf-8" />
	<title>888666644's Music Webside</title>
	<link rel="shortcut icon" href="pic.png" type="image/x-icon">
</head>
<body style="background-image: linear-gradient(#c6bdff, #f2f0ff);font-family:'Franklin Gothic Medium', 'Arial Narrow', Arial, sans-serif;min-height: 1280px;">
	<div style="text-align:center">
		<b style="color: #FFFFF0;font-size: 35px;">888666644's Music Webside<br></b>
	</div>
	<div style="background-color:#FFFFFF;width: 1200px;margin:auto;border-radius: 25px;">
		<br>
		<h2>Music List:</h2>
\'\'\'
foot = \'\'\'
		<hr>
		<div style="width: 1200px;text-align:center">
			<p>No More!</p>
		</div>
	</div>
\'\'\'
file = open("index.html","w")
file.write(head)
lsdata=[]
try:
	lsdata = os.listdir("./music")
except FileNotFoundError:
	os.mkdir("./music")
for data in lsdata:
	musicpath = "./music/"+data+"/music.mp3"
	print(musicpath)
	print(data)
	_str = "<hr><h2>"+data+"</h2><br><audio controls><source src=\\\""+musicpath+"\\\" type=\\\"audio/mpeg\\\"></audio>"
	file.write(_str)
file.write(foot)
file.close()
print("Program ended")
'''
try:
	os.mkdir("music")
except FileExistsError:
	pass
os.chdir("./music")
os.mkdir("0example")
os.chdir("./0example")
file = open("./upd.py","w")
file.write(file_0example)
file.close()