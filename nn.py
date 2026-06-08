import numpy as np
import sys
import matplotlib as mlt
np.random.seed(0)

X=[[1.1 , 2.2 , 3.3],
        [1 , 2 , 3],
        [.1 , .2 , .3]]

class layer_dense:
    def __init__(self, n_inputs, n_neurons):
        self.weights=0.10*np.random.randn(n_inputs, n_neurons)
        self.biases=np.zeros((1, n_neurons))
    def forward(self , inputs):
        self.output = np.dot(inputs , self.weights) + self.biases

layer1=layer_dense(3,5)
layer2=layer_dense(5,2)

layer1.forward(X)
layer2.forward(layer1.output)
print(layer2.output)