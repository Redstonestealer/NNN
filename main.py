from loadMaterial import *
from nn import *
import numpy as np
from getTestData import getTestData
from data import Data
import threading
import time
import random

training = Material("data.bin")
testing = Material("test.bin")
print("Loaded training set with " + str(len(training.data)) + " elements")
print("Loaded test set with " + str(len(testing.data)) + " elements")
trainX = training.getData()
trainY = training.getResult()
testX = testing.getData()
testY = testing.getResult()

model = NeuralNetwork(256, 128, 10, "categorical_crossentropy")
epochs = 100000
learning_rate = 0.1
trainer = Trainer(model, "categorical_crossentropy")
finishTraining = False

def progress():
    lastCheck = 0
    while lastCheck <= epochs and not finishTraining:
        time.sleep(1)
        lastCheck = trainer.rep
        print(str(lastCheck*100/epochs) + "%")

# sets up progress counter
threading.Thread(None, progress, "progress").start()

trainer.train(trainX, trainY, testX, testY, epochs, learning_rate)
finishTraining=True

running = True

while running:
    data: Data = getTestData()
    if (data == None):
        running = False
        continue
    testX = np.array(data.data) / 256
    result = model.forward(testX)
    mostLikely = 0
    likeylihood = 0
    for i in range(len(result[0])):
        res = result[0][i]
        if res > likeylihood:
            likeylihood = res
            mostLikely = i
    print("AI thinks its a " + str(mostLikely))
## Convert y_test from one-hot encoding to labels
#y_test_labels = np.argmax(testY, axis=1)
## Evaluate the performance of the neural network
#predictions = np.argmax(model.forward(testX), axis=1)
#accuracy = np.mean(predictions == y_test_labels)
#print(f"Accuracy: {accuracy:.2%}")
