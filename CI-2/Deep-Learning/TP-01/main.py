import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Conv2D, MaxPooling2D, Flatten, Dropout, BatchNormalization
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
import warnings

warnings.filterwarnings("ignore")
# Load Fashion MNIST data
(X_train, y_train), (X_test, y_test) = tf.keras.datasets.fashion_mnist.load_data()

# Preprocess data (Scale and reshape for CNN)
X_train_scaled = X_train.reshape(-1, 28, 28, 1).astype('float32') / 255.0
X_test_scaled = X_test.reshape(-1, 28, 28, 1).astype('float32') / 255.0

def build_model():
    model = Sequential([
        # Block 1
        Conv2D(32, kernel_size=3, padding='same', activation='relu', input_shape=(28, 28, 1)),
        BatchNormalization(),
        Conv2D(32, kernel_size=3, padding='same', activation='relu'),
        BatchNormalization(),
        MaxPooling2D(pool_size=2),
        Dropout(0.25),
        
        # Block 2
        Conv2D(64, kernel_size=3, padding='same', activation='relu'),
        BatchNormalization(),
        Conv2D(64, kernel_size=3, padding='same', activation='relu'),
        BatchNormalization(),
        MaxPooling2D(pool_size=2),
        Dropout(0.25),
        
        # Classifier
        Flatten(),
        Dense(256, activation='relu'),
        BatchNormalization(),
        Dropout(0.5),
        Dense(10, activation='softmax')
    ])
    
    model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    return model

with tf.device('/GPU:0'):
    model = build_model()
    model.summary()
    
    # EarlyStopping helps stop training when validation loss stops improving
    early_stopping = EarlyStopping(monitor='val_loss', patience=10, restore_best_weights=True)
    
    # ReduceLROnPlateau lowers learning rate dynamically on a training plateau
    reduce_lr = ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=3, min_lr=1e-5)
    
    # Train the model mapping 20% of training data for validation
    history = model.fit(
        X_train_scaled, y_train,
        batch_size=64,
        epochs=50,
        validation_split=0.2, 
        callbacks=[early_stopping, reduce_lr],
        verbose=1
    )

print("\nEvaluating on Test Set...")
test_loss, test_acc = model.evaluate(X_test_scaled, y_test, verbose=1)
print(f"Test Accuracy: {test_acc:.4f}")