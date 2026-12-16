#l=input("File name to access:")
f=open("Solution21.txt","r")
x=len(f.readlines())
'''for i in f.readlines():
    y=i.strip().split(" ")
    z=len(y)
    w+=z'''
print("----------------------------------------------------")
print("Document Statistics Analyser")
print("----------------------------------------------------")
x=int(input("Select an operation:\n1)Calculate document statistics\n2)Display Document Content\n3)Exit the program\nEnter:"))
if x==1:
    print("--------DOCUMENT REPORT----------")
    print(f"Target File:Solution21.txt")
    print(f"Total Lines:{x}")