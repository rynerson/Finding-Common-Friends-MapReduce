# Finding-Common-Friends-MapReduce
WHAT: This program finds the common friends for two users.
WHY: The project helped me build more familiarity with the mapReduce framework.
HOW: The mapper takes a csv file as input. The csv file contains userIDs and friend lists. The mapper goes through the file row by row and extracts each userID and friendList from the file. Then, it loops through the friendID and builds a key pair with the friendID and userID with the smallest ID going first. It then prints out the key pair with the user friendlist. The shuffle and sort phase of hadoop will cause the key pairs that are the same to be grouped together. Then, the reducer goes through the output of the mapper in pairs and finds the intersection between the friendlists. It then outputs the key pair list with the common friends list.
TOOLS USED: Hadoop, Ubuntu VM, Visual Studio, Python.
HOW TO RUN: I included two shell files. The findFriends.sh is for the shorter file. The findFriends2.sh is for the longer file. You just run by typing ./filename.sh with filename being the file you want to run. 
