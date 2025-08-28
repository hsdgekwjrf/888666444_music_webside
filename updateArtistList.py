#encoding:utf-8
import os

head = '''
<!DOCTYPE html>
<html>

<head>
	<meta charset="utf-8" />
	<title>888666644's Music Webside</title>
	<link rel="shortcut icon" href="pic.png" type="image/x-icon">
</head>
<script>
	fetch('./artistlist.txt')
		.then(response => {
    	if (!response.ok) {
      		throw new Error('idk error.i think it is file err.');
    	}
    		return response.text();
  		})
		.then(data =>{
			document.getElementById('artist').textContent = data
		})
</script>
<body style="background-image: linear-gradient(#c6bdff, #f2f0ff);font-family:'Franklin Gothic Medium', 'Arial Narrow', Arial, sans-serif;min-height: 1280px;">
	<div style="text-align:center">
		<b style="color: #FFFFF0;font-size: 35px;">888666644's Music Webside<br></b>
	</div>
	<div style="background-color:#FFFFFF;width: 1200px;margin:auto;border-radius: 25px;">
		<br>
		<h2>Artist List:</h2>
		<hr>
'''
foot = '''
		<hr>
		<div style="width: 1200px;text-align:center">
			<p>No More!</p>
		</div>
	</div>
'''
file = open("index.html","w")
file.write(head)
lsdata = os.listdir("./music")
for data in lsdata:
	print(data)
	_str = "<h3><a href=\"./music/"+data+"/index.html\">"+data+"</a></h3><br>"
	updcmd = "python \"music/"+data+"/upd.py\""
	print(updcmd)
	os.system(updcmd)
	file.write(_str)
file.write(foot)
file.close()
print("Program ended")