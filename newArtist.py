import os
import shutil
os.chdir("./music")
artistName = input("artistName:")
shutil.copytree("./0example","./"+artistName)