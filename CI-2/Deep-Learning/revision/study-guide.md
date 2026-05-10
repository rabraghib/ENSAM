# Deep Learning Study Guide

### Based on: ANN (Part 1) + Deep Learning & Computer Vision (Part 2)

> **Pr. H. Moutachaouik - ENSAM Casablanca**

---

## TABLE OF CONTENTS

1. [ML vs Deep Learning](#1-ml-vs-deep-learning)
2. [The Artificial Neuron (Perceptron)](#2-the-artificial-neuron-perceptron)
3. [Artificial Neural Networks (ANN)](#3-artificial-neural-networks-ann)
4. [Activation Functions](#4-activation-functions)
5. [Loss Functions & Cost Functions](#5-loss-functions--cost-functions)
6. [Gradient Descent & Optimization](#6-gradient-descent--optimization)
7. [ANN Architecture Notation](#7-ann-architecture-notation)
8. [Coding an ANN with Keras](#8-coding-an-ann-with-keras)
9. [Image Encoding & Numerization](#9-image-encoding--numerization)
10. [Deep Neural Networks (DNN)](#10-deep-neural-networks-dnn)
11. [Hyperparameter Tuning (Grid Search)](#11-hyperparameter-tuning-grid-search)
12. [CNN - Convolutional Neural Networks](#12-cnn---convolutional-neural-networks)
13. [Pooling](#13-pooling)
14. [CNN Architectures](#14-cnn-architectures)
15. [Transfer Learning](#15-transfer-learning)
16. [Key Code Snippets - Cheat Sheet](#16-key-code-snippets---cheat-sheet)

---

## 1. ML vs Deep Learning

| Feature            | Machine Learning  | Deep Learning                    |
| ------------------ | ----------------- | -------------------------------- |
| Feature extraction | Manual (by human) | Automatic (by the network)       |
| Classification     | Separate step     | Combined with feature extraction |
| Data needed        | Less              | Large amounts                    |
| Architecture       | Shallow models    | Multiple hidden layers           |

**Key idea:** In ML, the pipeline is `Input → Feature Extraction → Classification → Output`. In Deep Learning, feature extraction **and** classification happen together inside the network.

---

## 2. The Artificial Neuron (Perceptron)

### Biological vs. Artificial Neuron

| Biological        | Artificial          |
| ----------------- | ------------------- |
| Incoming impulses | Inputs (X)          |
| Synapses          | Weights (W)         |
| Outgoing impulse  | Output activation   |
| Firing rate       | Activation function |

### Perceptron - The Building Block

A perceptron (neuron) is an algorithm used in **supervised learning** for **binary classification**. It has **4 components**:

1. **Input values X** - the features
2. **Weights w and Bias b** - learned parameters
3. **Weighted sum** of input values
4. **Activation function** - introduces non-linearity

### Two core operations inside every neuron:

```
z = w^T * X + b        (linear combination)
a = σ(z)               (activation)
```

> **⚠️ Exam tip:** Know both operations by heart. `z` is the pre-activation (linear), `a` is the post-activation (output of the neuron).

---

## 3. Artificial Neural Networks (ANN)

### Definition

An ANN:

- Processes complex data (hence the name _deep learning_)
- Is **inspired by biological neurons** of the human brain
- Is composed of **three types of layers**: input, hidden, output
- The smallest unit is called a **neuron**
- Neurons are just **mathematical operations producing an output**

### Layer Types

| Layer               | Role                                                        |
| ------------------- | ----------------------------------------------------------- |
| **Input Layer**     | Receives raw features (e.g., Area, Bedrooms, Distance, Age) |
| **Hidden Layer(s)** | Learns intermediate representations (unknown/latent)        |
| **Output Layer**    | Produces the prediction ŷ                                   |

### Example - House Price Prediction

- Inputs: X₁ = Area (ft²), X₂ = Bedrooms, X₃ = Distance to city, X₄ = Age
- Hidden layer: neurons that capture combinations of features
- Output: y = Price

### Notation

- `a^[0] = X` - input data (first layer)
- `a_i^[1]` - the i-th value of layer 1
- Each layer has its own parameters `w^[l]` and `b^[l]`

---

## 4. Activation Functions

### Why Activation Functions?

Without them, the entire network would be a **linear model** regardless of depth. They introduce **non-linearity**, allowing networks to learn complex patterns.

### Key Activation Functions - Formulas & Properties

| Name           | Formula                   | Range            | Use case                         |
| -------------- | ------------------------- | ---------------- | -------------------------------- |
| **Sigmoid**    | σ(x) = 1 / (1 + e^−x)     | (0, 1)           | Binary classification output     |
| **tanh**       | tanh(x)                   | (−1, 1)          | Hidden layers (centered)         |
| **ReLU**       | max(0, x)                 | [0, ∞)           | **Most common** in hidden layers |
| **Leaky ReLU** | max(0.1x, x)              | (−∞, ∞)          | Avoids dying ReLU                |
| **Maxout**     | max(w₁ᵀx + b₁, w₂ᵀx + b₂) | -                | Generalization of ReLU           |
| **ELU**        | x if x≥0; α(eˣ−1) if x<0  | -                | Smooth alternative to ReLU       |
| **Softmax**    | eˣⁱ / Σeˣʲ                | (0,1), sums to 1 | Multi-class output               |
| **Softplus**   | log(1 + eˣ)               | (0, ∞)           | Smooth ReLU                      |

### Sigmoid - Deep Dive

- Output is **always in [0, 1]** → interpreted as a probability
- Used in **binary classification** for the output layer
- Returns **> 0.5** if the example belongs to the class, **≤ 0.5** otherwise
- Goal: adjust w and b so that ŷ = σ(wᵀX + b) is a **high-quality estimate** of the probability that y = 1

### ReLU - Deep Dive

- φ(x) = max(x, 0)
- **Most widely used** in hidden layers
- Computationally efficient, reduces vanishing gradient problem

---

## 5. Loss Functions & Cost Functions

### Loss Function (per example)

Measures the error for a **single** training example.

**Sigmoid/Logistic loss:**

```
L(ŷ, y) = −(y·log(ŷ) + (1−y)·log(1−ŷ))
```

**Mean Squared Error (MSE):**

```
L(ŷ, y) = (y − ŷ)²
```

### Cost Function (over the whole dataset)

Averages the loss over all m examples:

```
J(w, b) = (1/m) · Σᵢ L(ŷ⁽ⁱ⁾, y⁽ⁱ⁾)
```

### Why do we need it?

The cost function is used to **adjust parameters w and b** - it quantifies the gap between model predictions ŷ and the real observations y.

### Multiple loss function types

- **Sum of squared errors** (regression)
- **Sigmoid/logistic loss** (binary classification)

> **⚠️ Exam tip:** Be able to compute L(ŷ, y) manually. Example: if y=1, ŷ=0.25: `L = −(1·log(0.25) + (1−1)·log(1−0.25)) = −log(0.25) ≈ 1.386`

---

## 6. Gradient Descent & Optimization

### Goal

Find values of **w** and **b** that **minimize J(w, b)**.

### Algorithm - Gradient Descent (3 steps)

1. **Initialize** w and b to random values (point A)
2. **Compute** the derivatives `dJ/dw` and `dJ/db`
3. **Update** parameters:

```
w = w − α · dJ(w,b)/dw
b = b − α · dJ(w,b)/db
```

Where **α (alpha) = learning rate** - controls the step size.

### Learning Rate Impact

| Learning Rate  | Effect                                     |
| -------------- | ------------------------------------------ |
| Too **large**  | Unstable training, oscillates, may diverge |
| Too **small**  | Slow, takes too long to converge           |
| **Just right** | Efficient, reliable convergence            |

### Momentum

- Used with SGD (Stochastic Gradient Descent)
- Accelerates SGD in the relevant direction
- Helps navigate plateaus

### Optimizers

| Optimizer    | Notes                                              |
| ------------ | -------------------------------------------------- |
| **SGD**      | Classic, slow                                      |
| **RMSprop**  | Adaptive learning rate                             |
| **Adam**     | Adaptive, combines momentum + RMSprop, widely used |
| **Nadam**    | Adam + Nesterov momentum                           |
| **Adagrad**  | Adaptive per-parameter                             |
| **Adadelta** | Extension of Adagrad                               |
| **Adamax**   | Variant of Adam                                    |

> **Grid Search result (from lecture):** Best optimizer was **Nadam** (0.705729), second best **Adam** and **RMSprop** (0.700521)

---

## 7. ANN Architecture Notation

### Hidden Layer

- The term **"hidden layer"** means the values at that level are **not observable** - we know the input and output, but not what's in between.

### Notation System

- `a^[0] = X` - input (layer 0)
- `a_i^[l]` - activation of the i-th neuron in layer l
- `w^[l]`, `b^[l]` - weight matrix and bias vector for layer l
- `a^[L] = ŷ` - final output

---

## 8. Coding an ANN with Keras

### Basic ANN Template (Churn Prediction)

```python
import keras
from keras.models import Sequential
from keras.layers import Dense

# Step 1: Initialize the model
model = Sequential()

# Step 2: Add layers
model.add(Dense(units, input_shape=(n_features,)))       # Input + first hidden layer
model.add(Dense(units, activation='relu'))                # Additional hidden layer(s)
model.add(Dense(1, activation='sigmoid'))                 # Output layer (binary)

# Step 3: Compile
model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# Step 4: Train
model.fit(X_train, y_train, epochs=10, batch_size=32)
```

### Fashion MNIST - Multi-class DNN

```python
import keras

fashion_mnist = keras.datasets.fashion_mnist
(train_images, train_labels), (test_images, test_labels) = fashion_mnist.load_data()

model = keras.Sequential([
    keras.layers.Flatten(input_shape=(28, 28)),    # Flatten 28x28 → 784
    keras.layers.Dense(128, activation='relu'),    # Hidden layer
    keras.layers.Dense(10, activation='softmax')   # Output: 10 classes
])

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

model.fit(train_images, train_labels, epochs=10)

test_loss, test_acc = model.evaluate(test_images, test_labels, verbose=2)
print('\nTest accuracy:', test_acc)
```

### Key Keras Concepts

| Concept                                  | Explanation                           |
| ---------------------------------------- | ------------------------------------- |
| `Sequential()`                           | Linear stack of layers                |
| `Dense(n)`                               | Fully connected layer with n neurons  |
| `Flatten()`                              | Converts multi-dim input to 1D vector |
| `activation='relu'`                      | ReLU activation                       |
| `activation='softmax'`                   | For multi-class output                |
| `activation='sigmoid'`                   | For binary classification             |
| `loss='binary_crossentropy'`             | Binary classification loss            |
| `loss='sparse_categorical_crossentropy'` | Multi-class, integer labels           |
| `optimizer='adam'`                       | Adam optimizer                        |

### Batching

- Process of splitting training data into **n batches (mini-batches)**
- e.g., 1000 images → 10 batches of 100

### Epoch

- **One forward pass + one backward pass** over all training examples
- More epochs = more weight updates

---

## 9. Image Encoding & Numerization

### How machines see images

- A digital image is a **sampled and quantized** image
- **Grayscale:** each pixel = integer between **0 (black)** and **255 (white)**
- **Binary image:** pixels = 0 or 1 only

### Grayscale example

- A 28×28 image = **784 pixels**
- Each pixel is a number in [0, 255]
- Entire image = a **28×28 matrix of integers**

### Color images (RGB)

- Represented by **3 matrices** (Red, Green, Blue channels)
- Each matrix determines the **quantity of that color** in the image
- Shape: (height, width, 3)

### Patterns a machine looks for

- **Contours** - most informative part of an image
- Regions
- Skeleton
- Interest points (corners)
- Lines
- Curves

---

## 10. Deep Neural Networks (DNN)

### Simple DNN (1 hidden layer) vs MLP (Multiple hidden layers)

| Feature           | Shallow Neural Network            | Deep MLP (DNN)                               |
| :---------------- | :-------------------------------- | :------------------------------------------- |
| **Hidden Layers** | 1                                 | Multiple                                     |
| **Accuracy**      | >80% (on simple problems)         | Significantly higher for complex tasks       |
| **Use Case**      | Basic classification & regression | Complex vision, NLP, and pattern recognition |

### Problems with MLP on raw images

1. **Large number of input variables** (pixels → weights)
2. **High memory usage**
3. **Long execution time**

### Solution → CNN (Convolutional Neural Networks)

Two-step approach:

1. **Preprocessing**: Replace the original image with a vector of **important features** (feature extraction)
2. **Classification**: Feed step 1 result into a neural network

---

## 11. Hyperparameter Tuning (Grid Search)

### What is Grid Search?

- Sets up a **grid of hyperparameter values**
- Retrains the model for each combination
- The combination with **highest accuracy is selected**
- Uses `GridSearchCV` from scikit-learn

### Grid Search Code Template

```python
from sklearn.model_selection import GridSearchCV

# Define parameter grid
param_grid = dict(batch_size=batch_size, epochs=epochs)

# Create grid search
grid = GridSearchCV(estimator=model, param_grid=param_grid)
grid_result = grid.fit(X, Y)

# Print best results
print("Best: %f using %s" % (grid_result.best_score_, grid_result.best_params_))
```

### What can you tune?

1. **Batch size & epochs** - `GridSearchCV`
2. **Optimizers** - SGD, Adam, Nadam, RMSprop, etc.
3. **Activation functions** - relu, sigmoid, tanh, softplus, etc.
4. **Dropout regularization** - prevent overfitting
5. **Number of neurons** - per hidden layer
6. **Learning rate & momentum** - for SGD

### Dropout Regularization

- Randomly **drops a percentage of neurons** during each epoch
- Prevents **overfitting**
- Applied during training only

```python
keras.layers.Dropout(rate=0.2)  # Drops 20% of neurons
```

### Overfitting vs Underfitting

|                | Underfitting          | Good Model                | Overfitting    |
| -------------- | --------------------- | ------------------------- | -------------- |
| Loss           | High                  | Low                       | Low            |
| Accuracy       | Low                   | High                      | Low (on test)  |
| Generalization | Doesn't capture logic | Captures underlying logic | Captures noise |

### Tuning Results from Lecture (for reference)

**Optimizers:**

- Best: Nadam (0.7057) > Adam/RMSprop (0.7005) > SGD (0.6693)

**Activation Functions:**

- Best: softplus (0.7292) ≈ relu (0.7279) > sigmoid (0.6862)

**Dropout:**

- Best: dropout_rate=0.1, weight_constraint=5 (0.7357)

**Neurons:**

- Best: 20 neurons (0.7422)

**Learning rate + Momentum:**

- Best: learn_rate=0.001, momentum=0.6 (0.6836)

---

## 12. CNN - Convolutional Neural Networks

### Standard CNN Architecture

```
Input Image → [Conv Layer → Pooling Layer]* → Flatten → Dense Layers → Output
```

### The Convolution Operation

- Applies a **filter (kernel)** to an image
- The kernel is a **small matrix** (3×3, 5×5, 9×9, ...)
- Produces a **feature map** - highlights certain characteristics

### What kernels detect:

- Blur, Sharpen, Outline (contour), Emboss, Edge detection

### Convolution with stride=1 example

For a 6×6 image with a 3×3 kernel:

```
Slide the kernel across the image, computing dot products
Output size = (input_size - kernel_size) / stride + 1
```

### Two convolutional layers

- **C1**: e.g., 3 filters → extracts basic features
- **C2**: e.g., 4 filters → extracts more complex features
- **Pooling** is strongly recommended between conv layers

### CNN Keras Code Template

```python
model = Sequential()
model.add(Conv2D(32, kernel_size=(3, 3), activation='relu', input_shape=input_shape))
model.add(MaxPool2D(pool_size=(2, 2)))
# ... more conv+pool blocks ...
model.add(Flatten())
model.add(Dense(128, activation='relu'))
model.add(Dense(num_classes, activation='softmax'))
```

---

## 13. Pooling

### Purpose

Reduces the **amount of information** while preserving its meaning (dimensionality reduction).

### Max Pooling

- Takes the **maximum** value from each region
- Better at preserving **sharp features**
- More commonly used

### Average Pooling

- Takes the **average** value from each region
- Smoother result

### Example - 2×2 Max Pooling on a 4×4 matrix:

```
Input:          Output (Max Pooling, 2x2):
1  3  2  9         8  9
7  4  1  5    →    8  4
8  5  2  3
4  2  1  4
```

---

## 14. CNN Architectures

### The 5 Major CNN Architectures

| Architecture  | Year | Key Contribution                                      |
| ------------- | ---- | ----------------------------------------------------- |
| **LeNet-5**   | 1998 | First successful CNN (Yann LeCun), handwritten digits |
| **AlexNet**   | 2012 | Dominated ILSVRC, ReLU, Dropout, GPU training         |
| **VGG**       | 2014 | Very deep (16-19 layers), simple uniform architecture |
| **Inception** | 2014 | Parallel convolutions, computationally efficient      |
| **ResNet**    | 2015 | Residual connections, enables very deep networks      |

### LeNet-5 (1998)

- Paper: "Gradient-Based Learning Applied to Document Recognition" - Yann LeCun
- Input: 32×32 grayscale
- Architecture:

| Layer  | Type            | Feature Maps | Size  | Kernel | Stride | Activation |
| ------ | --------------- | ------------ | ----- | ------ | ------ | ---------- |
| Input  | Image           | 1            | 32×32 | -      | -      | -          |
| 1      | Convolution     | 6            | 28×28 | 5×5    | 1      | tanh       |
| 2      | Avg Pooling     | 6            | 14×14 | 2×2    | 2      | tanh       |
| 3      | Convolution     | 16           | 10×10 | 5×5    | 1      | tanh       |
| 4      | Avg Pooling     | 16           | 5×5   | 2×2    | 2      | tanh       |
| 5      | Convolution     | 120          | 1×1   | 5×5    | 1      | tanh       |
| 6      | Fully Connected | -            | 84    | -      | -      | tanh       |
| Output | Fully Connected | -            | 10    | -      | -      | softmax    |

```python
# LeNet-5 Keras code
from keras import models, layers

class LeNet(models.Sequential):
    def __init__(self, input_shape, nb_classes):
        super().__init__()
        self.add(layers.Conv2D(6, kernel_size=(5,5), strides=(1,1), activation='tanh', input_shape=input_shape, padding='valid'))
        self.add(layers.AveragePooling2D(pool_size=(2,2), strides=(1,1), padding='valid'))
        self.add(layers.Conv2D(16, kernel_size=(5,5), strides=(1,1), activation='tanh', padding='valid'))
        self.add(layers.AveragePooling2D(pool_size=(2,2), strides=(2,2), padding='valid'))
        self.add(layers.Conv2D(120, kernel_size=(5,5), strides=(1,1), activation='tanh', padding='valid'))
        self.add(layers.Flatten())
        self.add(layers.Dense(84, activation='tanh'))
        self.add(layers.Dense(nb_classes, activation='softmax'))
        self.compile(loss=keras.losses.categorical_crossentropy, optimizer='SGD')
```

### AlexNet (2012)

- Paper: "ImageNet Classification with Deep Convolutional Neural Networks" - Alex Krizhevsky
- Input: **227×227×3** (color images)
- Won **ILSVRC 2012** (ImageNet Large Scale Visual Recognition Challenge)
- **1,000 object classes**, 1.2M training images

**Key innovations vs LeNet-5:**

- Uses **ReLU** (not tanh/sigmoid) → faster training
- Uses **Max Pooling** (not Avg Pooling)
- Uses **Overlapping Pooling** (same stride in pooling)
- Uses **Dropout regularization** (first time) between fully connected layers
- Conv layers fed directly into other conv layers (no pooling in between sometimes)
- **Data Augmentation** (PCA-based)
- Trained on **multiple GPUs**
- Uses **Softmax** output

| Layer  | Type        | Feature Maps | Size      | Kernel | Stride | Activation |
| ------ | ----------- | ------------ | --------- | ------ | ------ | ---------- |
| Input  | Image       | 1            | 227×227×3 | -      | -      | -          |
| 1      | Convolution | 96           | 55×55×96  | 11×11  | 4      | relu       |
| -      | Max Pooling | 96           | 27×27×96  | 3×3    | 2      | relu       |
| 2      | Convolution | 256          | 27×27×256 | 5×5    | 1      | relu       |
| -      | Max Pooling | 256          | 13×13×256 | 3×3    | 2      | relu       |
| 3      | Convolution | 384          | 13×13×384 | 3×3    | 1      | relu       |
| 4      | Convolution | 384          | 13×13×384 | 3×3    | 1      | relu       |
| 5      | Convolution | 256          | 13×13×256 | 3×3    | 1      | relu       |
| -      | Max Pooling | 256          | 6×6×256   | 3×3    | 2      | relu       |
| 6      | FC          | -            | 9216      | -      | -      | relu       |
| 7      | FC          | -            | 4096      | -      | -      | relu       |
| 8      | FC          | -            | 4096      | -      | -      | relu       |
| Output | FC          | -            | 1000      | -      | -      | softmax    |

Total: **~28 million parameters**

```python
# AlexNet Keras code (simplified)
import keras
from keras.models import Sequential
from keras.layers import Dense, Activation, Dropout, Flatten, Conv2D, MaxPooling2D
from keras.layers import BatchNormalization
import numpy as np
np.random.seed(1000)

model = Sequential()

# 1st Convolutional Layer
model.add(Conv2D(filters=96, input_shape=(224,224,3), kernel_size=(11,11), strides=(4,4), padding='valid'))
model.add(Activation('relu'))
# Max Pooling
model.add(MaxPooling2D(pool_size=(2,2), strides=(2,2), padding='valid'))

# 2nd Convolutional Layer
model.add(Conv2D(filters=256, kernel_size=(11,11), strides=(1,1), padding='valid'))
model.add(Activation('relu'))
# Max Pooling
model.add(MaxPooling2D(pool_size=(2,2), strides=(2,2), padding='valid'))

# 3rd Convolutional Layer
model.add(Conv2D(filters=384, kernel_size=(3,3), strides=(1,1), padding='valid'))
model.add(Activation('relu'))

# 4th Convolutional Layer
model.add(Conv2D(filters=384, kernel_size=(3,3), strides=(1,1), padding='valid'))
model.add(Activation('relu'))

# 5th Convolutional Layer
model.add(Conv2D(filters=256, kernel_size=(3,3), strides=(1,1), padding='valid'))
model.add(Activation('relu'))
model.add(MaxPooling2D(pool_size=(2,2), strides=(2,2), padding='valid'))

# Flatten → Fully Connected Layers
model.add(Flatten())
model.add(Dense(4096, input_shape=(224*224*3,)))
model.add(Activation('relu'))
model.add(Dropout(0.4))

model.add(Dense(4096))
model.add(Activation('relu'))
model.add(Dropout(0.4))

model.add(Dense(1000))
model.add(Activation('relu'))
model.add(Dropout(0.4))

# Output Layer
model.add(Dense(17))
model.add(Activation('softmax'))
```

### VGG (2014)

- Paper: "Very Deep Convolutional Networks for Large-Scale Image Recognition"
- Authors: Karen Simonyan & Andrew Zisserman (Visual Geometry Group)
- Submitted for **ILSVRC 2014**

**Key characteristics:**

- Uses **only 3×3 Conv kernels** (uniform)
- Very deep: **16 or 19 layers** (VGG-16 / VGG-19)
- Simple, elegant architecture

**VGG-16 vs VGG-19 - layer breakdown:**

- VGG-16: Conv3-64, Conv3-64, MaxPool → Conv3-128, Conv3-128, MaxPool → Conv3-256×3, MaxPool → Conv3-512×3, MaxPool → Conv3-512×3, MaxPool → FC-4096 → FC-4096 → FC-1000 → Softmax
- VGG-19: Same but with 4 conv layers in the last two blocks

```python
# Using pre-trained VGG16
from keras.preprocessing.image import load_img, img_to_array
from keras.applications.vgg16 import preprocess_input, decode_predictions, VGG16

# Load image
image = load_img('dog.jpg', target_size=(224, 224))
image = img_to_array(image)
image = image.reshape((1, image.shape[0], image.shape[1], image.shape[2]))
image = preprocess_input(image)

# Load pre-trained model
model = VGG16()

# Predict
yhat = model.predict(image)
label = decode_predictions(yhat)
label = label[0][0]
print('%s (%.2f%%)' % (label[1], label[2]*100))
```

---

## 15. Transfer Learning

### Definition

Transfer Learning is a **design methodology** (not a model/technique) that transfers knowledge between tasks or domains, instead of generalizing within a single specific task.

### Why use it?

- Training from scratch requires **massive labeled data** (expensive)
- Pre-trained networks already learned on **millions of images** covering broad concepts
- You can **reuse** their learned feature extractors

### Requirements

- Large quantities of data to tune millions of parameters
- For supervised learning: need many **labeled examples** (very costly)
- Pre-trained networks on broad domains (food, animals, objects...)

### Learning Corpora

| Corpus            | Domain                                      |
| ----------------- | ------------------------------------------- |
| **ImageNet**      | Image database (millions of labeled images) |
| **Penn Treebank** | Part-of-Speech tagging (NLP), took 7 years  |
| **COCO**          | Object detection, segmentation, captioning  |

### Task Types (from visual)

| Task                          | Description                            | Example                 |
| ----------------------------- | -------------------------------------- | ----------------------- |
| Semantic Segmentation         | Pixel-level classification, no objects | "GRASS, CAT, TREE, SKY" |
| Classification + Localization | Single object with bounding box        | "CAT"                   |
| Object Detection              | Multiple objects with bounding boxes   | "DOG, DOG, CAT"         |
| Instance Segmentation         | Multiple objects with masks            | "DOG, DOG, CAT"         |

### Famous Object Detection Models

- **YoloV5** - fast detection
- **Faster-RCNN** - accurate
- **EfficientDet d7**
- **Mask-RCNN** - instance segmentation
- **Detectron2**
- **TF2 Object Detection API**

---

## 16. Key Code Snippets - Cheat Sheet

### Complete ANN (Binary Classification)

```python
from keras.models import Sequential
from keras.layers import Dense

model = Sequential()
model.add(Dense(6, input_shape=(11,), activation='relu'))
model.add(Dense(6, activation='relu'))
model.add(Dense(1, activation='sigmoid'))

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model.fit(X_train, y_train, batch_size=32, epochs=100)
```

### CNN (Image Classification - Multi-class)

```python
model = Sequential()
model.add(Conv2D(32, kernel_size=(3, 3), activation='relu', input_shape=(28, 28, 1)))
model.add(MaxPool2D(pool_size=(2, 2)))
model.add(Conv2D(64, kernel_size=(3, 3), activation='relu'))
model.add(MaxPool2D(pool_size=(2, 2)))
model.add(Flatten())
model.add(Dense(128, activation='relu'))
model.add(Dropout(0.5))
model.add(Dense(10, activation='softmax'))

model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
```

### Grid Search with Keras

```python
from sklearn.model_selection import GridSearchCV
from keras.wrappers.scikit_learn import KerasClassifier  # or scikeras

def create_model(optimizer='adam'):
    model = Sequential()
    model.add(Dense(20, activation='relu', input_shape=(X.shape[1],)))
    model.add(Dense(1, activation='sigmoid'))
    model.compile(optimizer=optimizer, loss='binary_crossentropy', metrics=['accuracy'])
    return model

model = KerasClassifier(build_fn=create_model)
param_grid = {'optimizer': ['SGD', 'RMSprop', 'Adam', 'Nadam']}
grid = GridSearchCV(estimator=model, param_grid=param_grid)
grid_result = grid.fit(X, Y)
print("Best: %f using %s" % (grid_result.best_score_, grid_result.best_params_))
```

### Binary vs Multi-class - Quick Reference

|                   | Binary              | Multi-class                     |
| ----------------- | ------------------- | ------------------------------- |
| Output activation | sigmoid             | softmax                         |
| Loss function     | binary_crossentropy | sparse_categorical_crossentropy |
| Output neurons    | 1                   | N (number of classes)           |
| Label format      | 0 or 1              | Integer (0 to N-1)              |

---

## Summary - Most Important Formulas

| Formula                                 | Meaning                             |
| --------------------------------------- | ----------------------------------- |
| `z = wᵀX + b`                           | Linear combination (pre-activation) |
| `a = σ(z)`                              | Activation output                   |
| `σ(x) = 1/(1+e⁻ˣ)`                      | Sigmoid                             |
| `ReLU(x) = max(0,x)`                    | ReLU                                |
| `L(ŷ,y) = −(y·log(ŷ) + (1−y)·log(1−ŷ))` | Binary cross-entropy loss           |
| `J(w,b) = (1/m)·ΣL(ŷ⁽ⁱ⁾,y⁽ⁱ⁾)`          | Cost function                       |
| `w = w − α·dJ/dw`                       | Weight update (gradient descent)    |
| `b = b − α·dJ/db`                       | Bias update (gradient descent)      |
