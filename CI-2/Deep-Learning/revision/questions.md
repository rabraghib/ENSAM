# QCM - Deep Learning

### ANN, DNN, CNN & Transfer Learning

> Answer by checking the correct box(es). Some questions may have multiple correct answers.

---

## SECTION A - BEGINNER (1 point each)

---

**Q1.** What does ANN stand for?

- [ ] a) Advanced Neuron Network
- [x] b) Artificial Neural Network
- [ ] c) Automated Normalization Network
- [ ] d) Applied Network Notation

---

**Q2.** What is the formula for the weighted sum (pre-activation) inside a neuron?

- [ ] a) z = σ(X) + b
- [ ] b) a = σ(wᵀX)
- [x] c) z = wᵀX + b
- [ ] d) z = X / w + b

---

**Q3.** Which layer type receives the raw input features in a neural network?

- [ ] a) Hidden layer
- [ ] b) Output layer
- [ ] c) Convolutional layer
- [x] d) Input layer

---

**Q4.** What does a grayscale pixel value of 0 represent?

- [ ] a) White
- [ ] b) Gray
- [x] c) Black
- [ ] d) Transparent

---

**Q5.** In a digital color image, how many matrices are used to represent it?

- [ ] a) 1
- [ ] b) 4 (RGBA)
- [ ] c) 2
- [x] d) 3 (RGB)

---

**Q6.** What is the role of the activation function?

- [ ] a) To normalize input data
- [x] b) To introduce non-linearity into the network
- [ ] c) To compute the loss function
- [ ] d) To initialize weights randomly

---

**Q7.** The sigmoid function outputs values in which range?

- [ ] a) (−∞, +∞)
- [x] b) (0, 1)
- [ ] c) (−1, 1)
- [ ] d) (0, +∞)

---

**Q8.** In Keras, which class is used to create a linear stack of layers?

- [ ] a) `Model()`
- [ ] b) `Layer()`
- [x] c) `Sequential()`
- [ ] d) `Network()`

---

**Q9.** What does the `Flatten()` layer do in Keras?

- [ ] a) Normalizes pixel values to [0,1]
- [ ] b) Reduces the number of channels
- [x] c) Converts a multi-dimensional input into a 1D vector
- [ ] d) Applies pooling to reduce spatial dimensions

---

**Q10.** What is an epoch in neural network training?

- [ ] a) A single weight update
- [ ] b) A mini-batch of training samples
- [x] c) One forward pass and one backward pass over all training examples
- [ ] d) The number of neurons in a hidden layer

---

**Q11.** Which Keras optimizer is most commonly recommended as a default?

- [ ] a) SGD
- [ ] b) Adagrad
- [ ] c) Adadelta
- [x] d) Adam

---

**Q12.** What loss function should be used for binary classification in Keras?

- [ ] a) `mean_squared_error`
- [ ] b) `categorical_crossentropy`
- [ ] c) `sparse_categorical_crossentropy`
- [x] d) `binary_crossentropy`

---

**Q13.** What is the output of a ReLU activation for an input of −5?

- [ ] a) −5
- [ ] b) 5
- [ ] c) 1
- [x] d) 0

---

**Q14.** Which CNN architecture was the first to successfully apply convolutional neural networks to document recognition?

- [ ] a) AlexNet
- [ ] b) ResNet
- [x] c) LeNet-5
- [ ] d) VGG-16

---

**Q15.** What is the purpose of Max Pooling?

- [ ] a) To add non-linearity to the network
- [ ] b) To perform convolution with multiple filters
- [x] c) To reduce spatial dimensions while retaining dominant features
- [ ] d) To initialize weights

---

## SECTION B - INTERMEDIATE (2 points each)

---

**Q16.** Which of the following is the correct sigmoid function formula?

- [ ] a) σ(x) = eˣ / (1 + eˣ)
- [ ] b) σ(x) = max(0, x)
- [x] c) σ(x) = 1 / (1 + e⁻ˣ)
- [ ] d) σ(x) = x / (1 + |x|)

---

**Q17.** A perceptron performs two operations in order. What are they?

- [ ] a) Normalization, then classification
- [x] b) Weighted sum (`z = wᵀX + b`), then activation (`a = σ(z)`)
- [ ] c) Convolution, then pooling
- [ ] d) Forward pass, then backward pass

---

**Q18.** In logistic regression, what is the binary cross-entropy loss function `L(ŷ, y)`?

- [ ] a) `(y − ŷ)²`
- [ ] b) `|y − ŷ|`
- [x] c) `−(y·log(ŷ) + (1−y)·log(1−ŷ))`
- [ ] d) `(1/m)·Σ(y·log(ŷ))`

---

**Q19.** If you have a training set of 1000 images and a batch size of 100, how many batches are there per epoch?

- [ ] a) 100
- [ ] b) 1000
- [ ] c) 1
- [x] d) 10

---

**Q20.** What does "hidden layer" mean in ANN terminology?

- [ ] a) A layer that has no activation function
- [x] b) A layer whose values are not observable - we know inputs and outputs but not the intermediate values
- [ ] c) A layer that is only used during testing, not training
- [ ] d) The layer with the fewest neurons

---

**Q21.** What is the gradient descent weight update rule?

- [ ] a) `w = w + α · dJ/dw`
- [ ] b) `w = α − w · dJ/dw`
- [x] c) `w = w − α · dJ/dw`
- [ ] d) `w = w · (1 − α)`

---

**Q22.** Which activation function is defined as `max(0.1x, x)`?

- [ ] a) ReLU
- [ ] b) ELU
- [x] c) Leaky ReLU
- [ ] d) Softplus

---

**Q23.** What is the main difference between the **loss function** and the **cost function**?

- [ ] a) The cost function applies only to the test set, while the loss applies to training
- [x] b) The loss function measures error for a single example; the cost function averages loss over all training examples
- [ ] c) They are exactly the same thing
- [ ] d) The loss function is used for regression, the cost function for classification

---

**Q24.** In a CNN, what is a "kernel" (or convolution filter)?

- [ ] a) The output feature map produced by convolution
- [x] b) A small matrix (e.g., 3×3 or 5×5) slid across the image to extract features
- [ ] c) The pooling window used to reduce dimensions
- [ ] d) The fully connected layer at the end of the network

---

**Q25.** What is the Fashion MNIST dataset?

> this is not a good question, why would a teacher ask me about a dataset

- [ ] a) A dataset of handwritten digits with 10,000 images
- [ ] b) A dataset with 70,000 28×28 grayscale images across 10 fashion categories
- [ ] c) A color image dataset with 1M images of clothing
- [ ] d) A dataset used exclusively for object detection

---

**Q26.** What is the correct Keras code to add a 2D convolutional layer with 32 filters, a 3×3 kernel, ReLU activation, and input shape (28, 28, 1)?

- [ ] a) `model.add(Dense(32, kernel_size=(3,3), activation='relu', input_shape=(28,28,1)))`
- [x] b) `model.add(Conv2D(32, kernel_size=(3, 3), activation='relu', input_shape=(28, 28, 1)))`
- [ ] c) `model.add(Conv2D(filters=3, kernel_size=(32,32), activation='relu'))`
- [ ] d) `model.add(Convolution(32, (3,3), relu, (28,28,1)))`

---

**Q27.** AlexNet achieved its breakthrough using which dataset and competition?

> this is also not a good question to ask

- [ ] a) COCO dataset, MS Challenge 2012
- [ ] b) MNIST dataset, Kaggle 2012
- [ ] c) ImageNet dataset, ILSVRC 2012
- [ ] d) Pascal VOC dataset, VOC Challenge 2012

---

**Q28.** Which of the following is a correct Keras compile statement for **multi-class** classification with **integer** labels?

- [ ] a) `model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])`
- [ ] b) `model.compile(optimizer='sgd', loss='mean_squared_error', metrics=['accuracy'])`
- [x] c) `model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])`
- [ ] d) `model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['mse'])`

---

**Q29.** What is the correct formula for the cost function J(w, b)?

- [ ] a) `J(w,b) = L(ŷ, y)` for the last example only
- [ ] b) `J(w,b) = Σ L(ŷ⁽ⁱ⁾, y⁽ⁱ⁾)` (sum, no average)
- [x] c) `J(w,b) = (1/m) · Σᵢ L(ŷ⁽ⁱ⁾, y⁽ⁱ⁾)`
- [ ] d) `J(w,b) = max(L(ŷ⁽ⁱ⁾, y⁽ⁱ⁾))`

---

**Q30.** Which pooling method takes the average of values in a region?

- [ ] a) Max Pooling
- [ ] b) Min Pooling
- [ ] c) Global Pooling
- [x] d) Average Pooling

---

**Q31.** What does Dropout regularization do during training?

- [ ] a) Sets all weights to zero at the end of each epoch
- [x] b) Randomly removes a percentage of neurons during each epoch to prevent overfitting
- [ ] c) Doubles the learning rate after each batch
- [ ] d) Normalizes the output of each layer

---

**Q32.** Which activation function should be used in the output layer for a **multi-class classification** problem?

- [ ] a) ReLU
- [ ] b) Sigmoid
- [ ] c) tanh
- [x] d) Softmax

---

**Q33.** What is the main problem with using MLP (Multi-Layer Perceptron) directly on raw images?

- [ ] a) MLP cannot perform backpropagation on image data
- [ ] b) Images cannot be encoded as numbers
- [x] c) Too many input variables (pixels × weights), high memory usage, and long execution time
- [ ] d) MLP always produces random outputs on images

---

**Q34.** In the VGG architecture, what kernel size is used for ALL convolutional layers?

- [ ] a) 11×11
- [ ] b) 5×5
- [ ] c) 7×7
- [ ] d) 3×3

---

## SECTION C - ADVANCED (3 points each)

---

**Q35.** You are building a binary classifier to detect customer churn. Write the **minimum complete Keras code** (model definition, compile, and fit) using appropriate layers, activations, and loss. The input has 11 features.

- [ ] a)

```python
model = Sequential()
model.add(Dense(6, input_shape=(11,), activation='sigmoid'))
model.add(Dense(1, activation='relu'))
model.compile(optimizer='adam', loss='mse', metrics=['accuracy'])
model.fit(X_train, y_train)
```

- [x] b)

```python
model = Sequential()
model.add(Dense(6, input_shape=(11,), activation='relu'))
model.add(Dense(6, activation='relu'))
model.add(Dense(1, activation='sigmoid'))
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model.fit(X_train, y_train)
```

- [ ] c)

```python
model = Sequential()
model.add(Conv2D(6, kernel_size=(3,3), input_shape=(11,)))
model.add(Dense(1, activation='softmax'))
model.compile(optimizer='sgd', loss='binary_crossentropy')
model.fit(X_train, y_train)
```

- [ ] d)

```python
model = Sequential()
model.add(Dense(6, input_shape=(11,), activation='tanh'))
model.add(Dense(10, activation='softmax'))
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
model.fit(X_train, y_train)
```

---

**Q36.** Given the gradient descent update rules, if `α = 0.01`, `w = 0.5`, and `dJ/dw = 2`, what is the new value of w after one update?

- [ ] a) 0.52
- [x] b) 0.48
- [ ] c) 0.30
- [ ] d) 0.70

---

**Q37.** Which of the following statements about AlexNet vs LeNet-5 are **correct**? (Select ALL that apply)

- [ ] a) AlexNet uses ReLU while LeNet-5 uses tanh/logistic
- [ ] b) AlexNet uses Dropout regularization; LeNet-5 does not
- [ ] c) Both use the same input image dimensions
- [ ] d) AlexNet uses Max Pooling; LeNet-5 uses Average Pooling
- [ ] e) AlexNet trained on multiple GPUs; LeNet-5 did not

---

**Q38.** What is the output size of a convolutional layer given: input = 6×6, kernel = 3×3, stride = 1, no padding?

- [ ] a) 6×6
- [ ] b) 3×3
- [x] c) 4×4
- [ ] d) 2×2

---

**Q39.** In the following Keras code, what is wrong?

```python
model = Sequential()
model.add(Flatten(input_shape=(28, 28)))
model.add(Dense(128, activation='relu'))
model.add(Dense(10, activation='sigmoid'))
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
```

- [ ] a) `Flatten` cannot be the first layer
- [ ] b) The hidden layer should use `softmax` not `relu`
- [x] c) The output layer should use `softmax` instead of `sigmoid` for 10 classes (multi-class classification)
- [ ] d) `sparse_categorical_crossentropy` is wrong for integer labels

---

**Q40.** Using Grid Search to tune optimizers, the lecture showed these results:

- Nadam: 0.705729
- Adam: 0.700521
- RMSprop: 0.700521
- SGD: 0.669271
- Adadelta: 0.526042

Which statement is **most accurate**?

- [ ] a) SGD is always the best optimizer for all tasks
- [x] b) Nadam performed best, but Adam and RMSprop are close alternatives; Adadelta performed worst in this experiment
- [ ] c) All optimizers performed equally well, making the choice irrelevant
- [ ] d) Adadelta should always be preferred because it has no learning rate to tune

---

**Q41.** Which of the following correctly describes Transfer Learning?

- [ ] a) A technique where you train a model from scratch using a very large dataset
- [x] b) A design methodology that transfers knowledge learned on one task to another task, reusing pre-trained network weights
- [ ] c) A process of copying weight values from one layer to another within the same network
- [ ] d) An optimizer that transfers gradients between layers more efficiently

---

**Q42.** For a 2×2 Max Pooling on the following 4×4 matrix:

```
1  3  2  9
7  4  1  5
8  5  2  3
4  2  1  4
```

What is the output?

- [x] a) `[[7, 9], [8, 4]]`
- [ ] b) `[[3.75, 4.25], [4.75, 2.5]]`
- [ ] c) `[[1, 2], [4, 1]]`
- [ ] d) `[[4, 5], [8, 9]]`

---

**Q43.** What is the correct way to use a **pre-trained VGG16** model in Keras to classify an image?

- [ ] a)

```python
model = VGG16()
yhat = model.predict(raw_pixels)
```

- [x] b)

```python
from keras.applications.vgg16 import preprocess_input, decode_predictions, VGG16
image = load_img('img.jpg', target_size=(224, 224))
image = img_to_array(image)
image = image.reshape((1, image.shape[0], image.shape[1], image.shape[2]))
image = preprocess_input(image)
model = VGG16()
yhat = model.predict(image)
label = decode_predictions(yhat)
```

- [ ] c)

```python
model = Sequential()
model.add(VGG16())
model.compile(loss='categorical_crossentropy')
model.predict(image)
```

- [ ] d)

```python
model = VGG16(weights=None)
model.fit(X_train, y_train, epochs=100)
```

---

**Q44.** When computing the binary cross-entropy loss for y=1 and ŷ=0.25, what is L(ŷ, y)?

- [ ] a) `−log(0.75) ≈ 0.288`
- [ ] b) `(1 − 0.25)² = 0.5625`
- [x] c) `−log(0.25) ≈ 1.386`
- [ ] d) `0.25 × 0.75 = 0.1875`

---

**Q45.** Which statement about the **learning rate α** in gradient descent is **false**?

- [ ] a) A very large learning rate can cause the model to diverge
- [ ] b) A very small learning rate leads to slow but reliable convergence
- [x] c) The learning rate has no impact on convergence speed
- [ ] d) Using momentum helps accelerate SGD in the relevant direction

---

**Q46.** Consider this CNN code. What does it classify and how many output classes does it have?

```python
model = keras.Sequential([
    keras.layers.Flatten(input_shape=(28, 28)),
    keras.layers.Dense(128, activation='relu'),
    keras.layers.Dense(10, activation='softmax')
])
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
```

- [ ] a) Binary classification (cat vs dog), 2 classes
- [ ] b) Object detection on color images, 10 bounding boxes
- [x] c) Multi-class classification (e.g., Fashion MNIST), 10 classes
- [ ] d) Regression task predicting 10 continuous values

---

**Q47.** What are the **three problems** with using MLPs on raw image data, and what is the proposed solution?

- [ ] a) Problems: slow GPU, poor libraries, no data. Solution: use more RAM
- [x] b) Problems: large number of variables, high memory usage, long execution time. Solution: CNN with a preprocessing step that replaces the image with a feature vector
- [ ] c) Problems: no GPU support, no color support, no batch support. Solution: use grayscale images only
- [ ] d) Problems: activation functions are slow, pooling is unavailable, ReLU doesn't work. Solution: switch to sigmoid everywhere

---

**Q48.** In Grid Search with Keras, which of the following is the correct import and usage pattern?

- [ ] a)

```python
from keras.utils import GridSearch
grid = GridSearch(model, param_grid)
```

- [x] b)

```python
from sklearn.model_selection import GridSearchCV
param_grid = dict(batch_size=[10, 20], epochs=[10, 50])
grid = GridSearchCV(estimator=model, param_grid=param_grid)
grid_result = grid.fit(X, Y)
print("Best: %f using %s" % (grid_result.best_score_, grid_result.best_params_))
```

- [ ] c)

```python
from sklearn.grid import SearchCV
grid = SearchCV(model, {'lr': [0.01, 0.1]})
grid.fit(X, Y)
```

- [ ] d)

```python
import keras
grid = keras.GridSearch(epochs=[10,20], batch=[32,64])
grid.fit(model, X, Y)
```

---

**Q49.** Which of the following correctly describes the **AlexNet architecture** input and output?

- [ ] a) Input: 28×28×1 grayscale, Output: 10 classes using sigmoid
- [ ] b) Input: 32×32 grayscale, Output: 10 classes using tanh
- [ ] c) Input: 227×227×3 color, Output: 1000 classes using softmax
- [ ] d) Input: 224×224×3 color, Output: 17 classes using relu

---

**Q50.** What happens during **Dropout** with `rate=0.5` in a layer of 100 neurons?

- [ ] a) 50 neurons are permanently removed from the model
- [ ] b) All 100 neurons have their weights halved
- [x] c) Approximately 50 neurons are randomly set to zero (ignored) during each training step, but all are active during inference
- [ ] d) The layer output is multiplied by 0.5 at all times

---

**Q51.** In the LeNet-5 architecture, what activation function is used throughout the hidden layers?

- [ ] a) ReLU
- [ ] b) Sigmoid
- [ ] c) Softmax
- [x] d) tanh

---

**Q52.** What does the following Grid Search result tell you?

```
Best: 0.742188 using {'neurons': 20}
0.696615 with: {'neurons': 1}
0.717448 with: {'neurons': 5}
0.726562 with: {'neurons': 10}
0.742188 with: {'neurons': 20}
0.733073 with: {'neurons': 25}
0.740885 with: {'neurons': 30}
```

- [ ] a) More neurons always gives better accuracy
- [ ] b) Fewer neurons always gives better accuracy
- [x] c) 20 neurons gave the best accuracy (0.7422), and accuracy does not strictly increase with more neurons
- [ ] d) The model is overfitting with 20 neurons since it matches the training data too well

---

**Q53.** Which of the following best describes the convolution operation?

- [ ] a) Computing the average intensity of the entire image
- [ ] b) Multiplying the input image by a fixed weight matrix
- [x] c) Sliding a small kernel (filter) matrix over the input image, computing a dot product at each position to produce a feature map
- [ ] d) Applying max pooling to the input image before feeding it into the network

---

**Q54.** What is the key difference between **Semantic Segmentation** and **Object Detection**?

- [ ] a) Semantic Segmentation detects multiple objects with bounding boxes; Object Detection labels every pixel
- [ ] b) They are the same task with different names
- [ ] c) Semantic Segmentation classifies every pixel in the image (no individual objects); Object Detection identifies and localizes multiple objects with bounding boxes
- [x] d) Object Detection can only detect one object per image; Semantic Segmentation can detect multiple

---

**Q55.** You are implementing a CNN for image classification. The input images are 28×28 grayscale. Complete the `input_shape` parameter:

```python
model.add(Conv2D(32, kernel_size=(3,3), activation='relu', input_shape=___))
```

- [ ] a) `(28, 28)`
- [ ] b) `(784,)`
- [x] c) `(28, 28, 1)`
- [ ] d) `(1, 28, 28, 3)`

---

**Q56.** Which of these training corpora is used for pre-training models in computer vision tasks via Transfer Learning?

- [ ] a) Penn Treebank
- [ ] b) COCO
- [ ] c) ImageNet
- [x] d) Both b) and c)

---

**Q57.** In Max Pooling with a 2×2 window and stride 2, what is the output size for a 4×4 input?

- [ ] a) 4×4
- [ ] b) 3×3
- [ ] c) 1×1
- [x] d) 2×2

---

**Q58.** What does the `decode_predictions()` function do when using VGG16 in Keras?

- [ ] a) Encodes the image into a numerical matrix
- [x] b) Converts the raw model output probabilities into human-readable class labels
- [ ] c) Decodes the weights of the pre-trained model
- [ ] d) Removes the top classification layer from VGG16

---

**Q59.** What is the total number of trainable parameters in AlexNet (approximately)?

- [ ] a) 28,000
- [ ] b) 138 million
- [x] c) 28 million
- [ ] d) 2.3 million

---

**Q60.** In the context of deep learning for image classification, what is a "Feature Map"?

- [ ] a) A dictionary mapping class labels to pixel values
- [x] b) The output produced after applying a convolutional filter to an input image - represents detected patterns (edges, textures, etc.)
- [ ] c) The flattened 1D vector fed into fully connected layers
- [ ] d) A visualization of the final classification probabilities

---

_End of QCM - Good luck! 🎯_
