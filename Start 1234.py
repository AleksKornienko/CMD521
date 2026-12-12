import io

fileName = f'C:\\TEMP\\CMD521\\2.log'
fileNameWR = f'C:\\TEMP\\CMD521\\1.txt'
'''try:
    fileObj = open(fileName)
    fO = open(fileNameWR,"a")
    #if fileObj and fO:
        #f = fileObj.read(6)
        #f1 = fileObj.readline()
        #f2 = fileObj.readlines()
        #for line in fileObj:
        #    print(line)
        
        #print(f"File {fileName} is open")
        print(f"Files reads - {f}")
        #print(f"Files read line - {f1}")
        #for i in range(5):
        #    fO.write(f"Line N{i} - Hello World!!!!! \n")
except:
    print(f"File {fileName} not found")
fileObj.close()
fO.close()
'''
with open(fileName) as inFiles, open(fileNameWR,"w") as outFiles:
    f1 = inFiles.readline()
    f1 = f1.lower()
    outFiles.write(f1)
#inFiles.close()
outFiles.close()
