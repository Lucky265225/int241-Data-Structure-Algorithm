# 67130500005
# Jackapong Karapinvong


# 1.Check if the list is empty
# 2.Get the number of items in the list
# 3.Append an item to the list (i.e., add at the end of the list)
# 4.Prepend an item to the list (i.e., add at the front of the list)
# 5.Insert an item at a given position [not beyond the end of the list]
# 6.Read the item at a given position
# 7.Replace the item at a given position with another item
# 8.Delete the item at a given position

pylist = ["lucky","poom",12345]

#1
print("No.1")
if pylist :
    print("pylist is not empty")
else :
    print("pylist is empty")

#2
print("No.2")
print(f"number of pylist : {len(pylist)}")

#3
print("No.3")
print(f"pylist before append : {pylist}")
pylist.append("append")
print(f"pylist after append : {pylist}")

#4
print("No.4")
print(f"pylist before prepend : {pylist}")
pylist.insert(0,"prepend")
print(f"pylist after prepend : {pylist}")

#5
print("No.5")
def insertListByPosition(position,value) :
    if position > len(pylist):
        return "Can't insert in pylist"
    pylist.insert(position,value)
    return f"Can insert in pylist : {pylist}"
print(insertListByPosition(7,"insert"))
print(insertListByPosition(2,"insert"))

#6
print("No.6")
def readListByPosition(position) :
    return f"this position {position} in pylist : {pylist[position]}"
print(readListByPosition(0))
print(readListByPosition(2))

#7
print("No.7")
def replaceListByPosition(position,value) :
    pylist[position] = value
    return f"Replace this position {position} in pylist : {pylist[position]} -> {pylist}"
print(replaceListByPosition(4,"mix"))

#8
print("No.8")
def removeListByPosition(position) :
    pylist.pop(position)
    return f"Remove this position {position} in pylist : {pylist}"
print(removeListByPosition(4))