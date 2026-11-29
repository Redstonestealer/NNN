import numpy as np
class Data:
    def __init__(self, content):
        self.number = content[0]
        self.data = content[1:257]
class Material:
    data=[]
    def __init__(self, file):
        self.data=[]
        self.filename = file
        file = open(self.filename, "rb")
        content = file.read()
        file.close()

        if not len(content) % 257 == 0:
            print("File size is not divisible by 65")
        for i in range(len(content) // 257):
            self.data.append(Data(content[i*257:i*257+257]))

    def getData(self):
        return np.array([
            [self.data[i].data[j]/256 for j in range(256)] for i in range(len(self.data))
        ])
    def getResult(self):
        return np.array([
            [(1 if self.data[i].number==j else 0) for j in range(10)] for i in range(len(self.data))
        ])