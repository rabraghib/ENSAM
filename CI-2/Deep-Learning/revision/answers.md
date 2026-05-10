# QCM ANSWERS - Deep Learning

### Answer Key + Explanations

---

## SECTION A - BEGINNER

| Q   | Answer                                                                   | Explanation                                                                          |
| --- | ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| Q1  | **b) Artificial Neural Network**                                         | ANN = Artificial Neural Network, the standard term                                   |
| Q2  | **c) z = wᵀX + b**                                                       | This is the linear combination (pre-activation). `a = σ(z)` comes after.             |
| Q3  | **d) Input layer**                                                       | The input layer receives the raw features directly                                   |
| Q4  | **c) Black**                                                             | 0 = Black (minimum intensity), 255 = White (maximum intensity)                       |
| Q5  | **d) 3 (RGB)**                                                           | Color images use 3 matrices: Red, Green, Blue channels                               |
| Q6  | **b) To introduce non-linearity into the network**                       | Without activation functions, the network would be purely linear regardless of depth |
| Q7  | **b) (0, 1)**                                                            | Sigmoid always outputs a value strictly between 0 and 1                              |
| Q8  | **c) Sequential()**                                                      | `Sequential()` creates a linear stack of layers in Keras                             |
| Q9  | **c) Converts a multi-dimensional input into a 1D vector**               | e.g., 28×28 image → 784-element vector                                               |
| Q10 | **c) One forward pass and one backward pass over all training examples** | An epoch = one complete pass through the entire training dataset                     |
| Q11 | **d) Adam**                                                              | Adam is the most commonly recommended default optimizer                              |
| Q12 | **d) binary_crossentropy**                                               | For binary classification (0 or 1), always use `binary_crossentropy`                 |
| Q13 | **d) 0**                                                                 | ReLU = max(0, x). For x=−5: max(0, −5) = 0                                           |
| Q14 | **c) LeNet-5**                                                           | LeNet-5 (1998) by Yann LeCun was the first successful CNN                            |
| Q15 | **c) To reduce spatial dimensions while retaining dominant features**    | Pooling downsamples feature maps while preserving important information              |

---

## SECTION B - INTERMEDIATE

| Q   | Answer                                                                                                 | Explanation                                                                                     |
| --- | ------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------- |
| Q16 | **c) σ(x) = 1 / (1 + e⁻ˣ)**                                                                            | This is the standard sigmoid formula. Option a) is equivalent mathematically but less standard. |
| Q17 | **b) Weighted sum (`z = wᵀX + b`), then activation (`a = σ(z)`)**                                      | These are the two operations that happen inside every neuron                                    |
| Q18 | **c) `−(y·log(ŷ) + (1−y)·log(1−ŷ))`**                                                                  | This is the binary cross-entropy (logistic loss) formula                                        |
| Q19 | **d) 10**                                                                                              | 1000 images ÷ 100 per batch = 10 batches per epoch                                              |
| Q20 | **b) A layer whose values are not observable**                                                         | Hidden = we know input and output but the intermediate layer values are hidden                  |
| Q21 | **c) `w = w − α · dJ/dw`**                                                                             | Gradient descent subtracts (moves against the gradient)                                         |
| Q22 | **c) Leaky ReLU**                                                                                      | Leaky ReLU = max(0.1x, x), allowing a small negative slope                                      |
| Q23 | **b) Loss = single example; Cost = average over all examples**                                         | Loss is per sample, cost function J(w,b) averages across m training examples                    |
| Q24 | **b) A small matrix slid across the image to extract features**                                        | The kernel/filter is the small matrix (3×3, 5×5, 9×9...) used in convolution                    |
| Q25 | **b) 70,000 28×28 grayscale images across 10 fashion categories**                                      | Fashion MNIST: 60,000 training + 10,000 testing, 10 classes (T-shirt, Trousers, etc.)           |
| Q26 | **b) `model.add(Conv2D(32, kernel_size=(3, 3), activation='relu', input_shape=(28, 28, 1)))`**         | Correct Conv2D syntax: first arg = filters, then kernel_size, activation, input_shape           |
| Q27 | **c) ImageNet dataset, ILSVRC 2012**                                                                   | AlexNet won ILSVRC 2012 (ImageNet Large Scale Visual Recognition Challenge)                     |
| Q28 | **c) `model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])`** | `sparse_categorical_crossentropy` is for multi-class with integer (not one-hot) labels          |
| Q29 | **c) `J(w,b) = (1/m) · Σᵢ L(ŷ⁽ⁱ⁾, y⁽ⁱ⁾)`**                                                             | Cost function is the **average** of losses over m training examples                             |
| Q30 | **d) Average Pooling**                                                                                 | Average Pooling takes the mean value of a region                                                |
| Q31 | **b) Randomly removes a percentage of neurons during each epoch**                                      | Dropout prevents overfitting by randomly setting neuron outputs to 0 during training            |
| Q32 | **d) Softmax**                                                                                         | Softmax outputs a probability distribution over N classes (values sum to 1)                     |
| Q33 | **c) Too many input variables, high memory usage, long execution time**                                | A 224×224×3 image has 150,528 inputs - multiplied by all neurons = millions of weights          |
| Q34 | **d) 3×3**                                                                                             | VGG exclusively uses 3×3 convolution filters throughout - this was its key design choice        |

---

## SECTION C - ADVANCED

**Q35 - Answer: b)**

```python
model = Sequential()
model.add(Dense(6, input_shape=(11,), activation='relu'))  # Hidden layer 1
model.add(Dense(6, activation='relu'))                      # Hidden layer 2
model.add(Dense(1, activation='sigmoid'))                   # Output: binary (0 or 1)
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model.fit(X_train, y_train)
```

> **Why b)?** Binary classification → output = 1 neuron + sigmoid. Loss = binary_crossentropy. Hidden layers use relu. input_shape=(11,) for 11 features.
>
> - a) is wrong: relu on output and mse loss are incorrect for binary classification
> - c) is wrong: Conv2D cannot take a 1D input_shape of (11,)
> - d) is wrong: softmax + categorical_crossentropy = multi-class, not binary

---

**Q36 - Answer: b) 0.48**

> `w_new = w − α × dJ/dw = 0.5 − 0.01 × 2 = 0.5 − 0.02 = 0.48`

---

**Q37 - Answer: a), b), d), e)** _(Multiple correct)_

- ✅ **a)** AlexNet uses ReLU; LeNet-5 uses tanh/logistic
- ✅ **b)** AlexNet introduced Dropout; LeNet-5 has no Dropout
- ❌ **c)** Different input sizes: LeNet-5 = 32×32 grayscale; AlexNet = 227×227×3 color
- ✅ **d)** AlexNet uses Max Pooling; LeNet-5 uses Average Pooling
- ✅ **e)** AlexNet was designed to run on multiple GPUs

---

**Q38 - Answer: c) 4×4**

> Output size = (input_size − kernel_size) / stride + 1 = (6 − 3) / 1 + 1 = **4** So output = 4×4

---

**Q39 - Answer: c)**

> The output layer uses `sigmoid` but there are **10 classes** → this is multi-class classification, not binary. The correct activation is `softmax`.
>
> - `sparse_categorical_crossentropy` IS correct for integer labels → d) is not the answer
> - Flatten CAN be the first layer → a) is wrong
> - Hidden layer using relu is fine → b) is wrong

---

**Q40 - Answer: b)**

> Nadam (0.7057) performed best in this specific experiment. Adam and RMSprop were close. Adadelta (0.5260) performed worst. The results are task-specific - not all optimizers perform equally, and you should experiment with grid search.

---

**Q41 - Answer: b)**

> Transfer Learning is a **design methodology** that transfers knowledge from one domain to another by reusing pre-trained model weights. It is NOT a technique for training from scratch.

---

**Q42 - Answer: a) `[[7, 9], [8, 4]]`**

```
Region top-left:    max(1,3,7,4) = 7   | Region top-right:    max(2,9,1,5) = 9
Region bottom-left: max(8,5,4,2) = 8   | Region bottom-right: max(2,3,1,4) = 4

Output: [[7, 9],
         [8, 4]]
```

---

**Q43 - Answer: b)**

> The correct pipeline for VGG16 prediction:
>
> 1. Load image with correct target_size (224, 224)
> 2. Convert to array
> 3. Reshape to (1, h, w, c)
> 4. Preprocess with `preprocess_input()`
> 5. Load `VGG16()` (pre-trained weights)
> 6. `model.predict(image)` → raw probabilities
> 7. `decode_predictions(yhat)` → human-readable labels

---

**Q44 - Answer: c) `−log(0.25) ≈ 1.386`**

> `L(ŷ, y) = −(y·log(ŷ) + (1−y)·log(1−ŷ))` With y=1 and ŷ=0.25: `L = −(1·log(0.25) + 0·log(0.75)) = −log(0.25) ≈ 1.386` The term with (1−y) disappears since y=1.

---

**Q45 - Answer: c) "The learning rate has no impact on convergence speed"**

> This is **FALSE**. The learning rate directly controls convergence speed and stability:
>
> - Too large → oscillation/divergence
> - Too small → very slow convergence Options a), b), d) are all **true** statements.

---

**Q46 - Answer: c) Multi-class classification (e.g., Fashion MNIST), 10 classes**

> - Input: 28×28 images (Fashion MNIST)
> - `Flatten(28,28)` → 784 inputs
> - Output: Dense(10, softmax) → 10 class probability scores
> - Loss: `sparse_categorical_crossentropy` → multi-class with integer labels

---

**Q47 - Answer: b)**

> **Three problems with MLP on raw images:**
>
> 1. Large number of variables (pixels × weights)
> 2. High memory usage
> 3. Long execution time
>
> **Proposed solution (CNN approach):**
>
> 4. Preprocessing step: replace image with a vector of important features (convolution + pooling)
> 5. Feed feature vector into the neural network for classification

---

**Q48 - Answer: b)**

```python
from sklearn.model_selection import GridSearchCV
param_grid = dict(batch_size=[10, 20], epochs=[10, 50])
grid = GridSearchCV(estimator=model, param_grid=param_grid)
grid_result = grid.fit(X, Y)
print("Best: %f using %s" % (grid_result.best_score_, grid_result.best_params_))
```

> GridSearchCV comes from **scikit-learn**, not Keras. The `estimator` parameter takes the Keras model wrapped in a scikit-learn compatible wrapper.

---

**Q49 - Answer: c) Input: 227×227×3 color, Output: 1000 classes using softmax**

> AlexNet:
>
> - Input: 227×227×3 (color image, 3 channels)
> - Designed for ImageNet: 1000 object classes
> - Output activation: Softmax
> - (Note: some sources say 224×224 but the lecture specifies 227×227)

---

**Q50 - Answer: c)**

> Dropout(0.5) randomly sets approximately **50% of neurons to zero** during each training step (forward and backward pass). During **inference/prediction**, all neurons are active and outputs are scaled appropriately. The dropped neurons change randomly each step - it's never permanent.

---

**Q51 - Answer: d) tanh**

> LeNet-5 uses **tanh** as the activation function for all hidden/convolutional layers. It uses **softmax** only at the output layer. This distinguishes it from AlexNet which uses ReLU.

---

**Q52 - Answer: c) 20 neurons gave the best accuracy; accuracy does not strictly increase with more neurons**

> The results show that 20 neurons achieved 0.7422 (best), but 25 neurons only achieved 0.7331 and 30 neurons 0.7409. This demonstrates that more neurons ≠ always better - there is an optimal point, and this is why Grid Search is used.

---

**Q53 - Answer: c)**

> Convolution = sliding a small kernel matrix over the input image and computing the **dot product** (element-wise multiply + sum) at each position, producing a **feature map** that highlights certain visual patterns.

---

**Q54 - Answer: c)**

> - **Semantic Segmentation**: Classifies every pixel → labels like "GRASS, CAT, TREE, SKY" with no distinct object boundaries
> - **Object Detection**: Detects and localizes individual objects with **bounding boxes** → "DOG, DOG, CAT" as separate identified entities
> - **Instance Segmentation** goes further: distinguishes individual instances with pixel masks

---

**Q55 - Answer: c) `(28, 28, 1)`**

> For grayscale images with Conv2D:
>
> - Height = 28, Width = 28, Channels = **1** (grayscale)
> - Color images would be `(28, 28, 3)`
> - `(28, 28)` without channels would cause an error with Conv2D
> - `(784,)` is for after Flatten (for Dense layers)

---

**Q56 - Answer: d) Both b) and c)**

> - **ImageNet** → computer vision pre-training (millions of labeled images)
> - **COCO** → object detection, segmentation, captioning (large-scale)
> - **Penn Treebank** → NLP (Part-of-Speech tagging), NOT computer vision

---

**Q57 - Answer: d) 2×2**

> With 2×2 Max Pooling and stride=2: Output size = (input_size) / stride = 4 / 2 = **2** So output = **2×2**

---

**Q58 - Answer: b) Converts raw model output probabilities into human-readable class labels**

> `decode_predictions(yhat)` takes the probability vector output from VGG16 and maps it to human-readable class names from the 1000 ImageNet categories (e.g., "Doberman", "tabby cat", etc.)

---

**Q59 - Answer: c) 28 million**

> AlexNet has approximately **28,054,492 trainable parameters** (as shown in the lecture's model summary). This is ~28 million, not 138 million (that's VGG16) and not 2.3 million.

---

**Q60 - Answer: b)**

> A **Feature Map** is the output produced after applying a convolution filter to an input image. It represents the detected patterns in the image (edges, textures, shapes, corners, etc.). Each filter produces one feature map, and with multiple filters you get multiple feature maps stacked as channels.

---

## SCORE REFERENCE

| Score     | Grade                             |
| --------- | --------------------------------- |
| 55–60 pts | 🏆 Excellent                      |
| 45–54 pts | ✅ Good                           |
| 35–44 pts | 📚 Average - review weak sections |
| Below 35  | 🔄 Needs more study               |

## QUICK REVISION TABLE - Most Tested Concepts

| Concept                             | Key Fact                                                      |
| ----------------------------------- | ------------------------------------------------------------- |
| Perceptron operations               | `z = wᵀX + b` then `a = σ(z)`                                 |
| Gradient descent update             | `w = w − α·dJ/dw`                                             |
| Binary classification               | sigmoid output + binary_crossentropy                          |
| Multi-class classification          | softmax output + sparse_categorical_crossentropy              |
| ReLU formula                        | max(0, x)                                                     |
| Sigmoid formula                     | 1 / (1 + e⁻ˣ) → range (0,1)                                   |
| Conv2D in Keras                     | `Conv2D(filters, kernel_size, activation, input_shape)`       |
| Grayscale pixel range               | 0 (black) to 255 (white)                                      |
| Color image representation          | 3 matrices (R, G, B)                                          |
| LeNet-5 activation                  | tanh (hidden), softmax (output)                               |
| AlexNet key innovations             | ReLU, Dropout, Max Pooling, GPU, Data Augmentation            |
| VGG kernel size                     | Always 3×3                                                    |
| Transfer Learning                   | Design methodology, not a model                               |
| Dropout                             | Randomly drops neurons during training to prevent overfitting |
| Grid Search import                  | `from sklearn.model_selection import GridSearchCV`            |
| Output size after conv              | (input − kernel) / stride + 1                                 |
| Output size after 2×2 pool stride 2 | input / 2                                                     |
