import os
for root,dirs,files in os.walk("C://Users//gupta//OneDrive//Desktop//Python Practice//HackerRank//Python"):
    print("Currents Directory:",root)
    print("Subdirectories:",dirs)
    print("Files:",files)
    print("----------------")

import os

for root, dirs, files in os.walk("C://Users//gupta//OneDrive//Desktop//Python Practice//HackerRank"):

    for file in files:
        print(file)