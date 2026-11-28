#!/usr/bin/env python3
import sys
import csv
reader = csv.reader(sys.stdin,delimiter=',')
#Print out the results
def emit(reducerKey, friendList):
      r1 = " ".join(reducerKey)
      fl = " ".join(friendList)
      print(f"{r1}\t{fl}")

#Build the sorted Key
def buildSortedKey(userId, friendID):
        sortedKey = []
        if userID < friendID:
                sortedKey.append(userId)
                sortedKey.append(friendID)
                return sortedKey
        else:
                sortedKey.append(friendID)
                sortedKey.append(userId)
                return sortedKey
#Go through each row in the leader
for row in reader:
    #Get the userID and friends
    userID = row[0].strip()
    friends = row[1].strip()
    #Turn the string of friends into a string
    friendList = friends.split()

    for friendID in friendList:
        reducerKey = buildSortedKey(userID, friendID)
        emit(reducerKey, friendList)





