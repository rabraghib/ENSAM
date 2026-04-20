import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Conv2D, MaxPooling2D, Flatten, Dropout, BatchNormalization
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
from sklearn.model_selection import train_test_split
import warnings

warnings.filterwarnings("ignore")

# Load Fashion MNIST data
(X_train, y_train), (X_test, y_test) = tf.keras.datasets.fashion_mnist.load_data()

# Data needs to be reshaped to (28, 28, 1) and scaled to [0, 1]
X_train_scaled = X_train.reshape(-1, 28, 28, 1).astype('float32') / 255.0
X_test_scaled = X_test.reshape(-1, 28, 28, 1).astype('float32') / 255.0

# Manually split training data to use a pure validation set separate from augmented data
X_train_split, X_val_split, y_train_split, y_val_split = train_test_split(
    X_train_scaled, y_train, test_size=0.2, random_state=42
)

# Define Data Augmentation for the images
datagen = ImageDataGenerator(
    rotation_range=10,        # Randomly rotate images up to 10 degrees
    width_shift_range=0.1,    # Randomly shift images horizontally by 10%
    height_shift_range=0.1,   # Randomly shift images vertically by 10%
    zoom_range=0.1,           # Randomly zoom into images by 10%
    horizontal_flip=True,     # Randomly flip images horizontally
    fill_mode='nearest'       # Strategy to fill in newly created pixels
)

# Fit the data generator exclusively on actual training data
datagen.fit(X_train_split)

def build_improved_model():
    model = Sequential([
        # Block 1 - 64 filters
        Conv2D(64, kernel_size=3, padding='same', activation='relu', input_shape=(28, 28, 1)),
        BatchNormalization(),
        Conv2D(64, kernel_size=3, padding='same', activation='relu'),
        BatchNormalization(),
        MaxPooling2D(pool_size=2),
        Dropout(0.3),
        
        # Block 2 - 128 filters
        Conv2D(128, kernel_size=3, padding='same', activation='relu'),
        BatchNormalization(),
        Conv2D(128, kernel_size=3, padding='same', activation='relu'),
        BatchNormalization(),
        MaxPooling2D(pool_size=2),
        Dropout(0.4),

        # Block 3 - 256 filters
        Conv2D(256, kernel_size=3, padding='same', activation='relu'),
        BatchNormalization(),
        Conv2D(256, kernel_size=3, padding='same', activation='relu'),
        BatchNormalization(),
        MaxPooling2D(pool_size=2),
        Dropout(0.4),
        
        # Classifier
        Flatten(),
        Dense(512, activation='relu'),
        BatchNormalization(),
        Dropout(0.5),
        Dense(10, activation='softmax')
    ])
    
    model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    return model

with tf.device('/GPU:0'):
    model = build_improved_model()
    model.summary()
    
    # Adjusted callbacks for a longer augmented training cycle
    early_stopping = EarlyStopping(monitor='val_loss', patience=15, restore_best_weights=True)
    reduce_lr = ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=4, min_lr=1e-5)
    
    batch_size = 64
    
    # Train the model mapping generator directly
    history = model.fit(
        datagen.flow(X_train_split, y_train_split, batch_size=batch_size),
        epochs=100,  # increased epochs as augmented network requires more time to converge
        steps_per_epoch=len(X_train_split) // batch_size,
        validation_data=(X_val_split, y_val_split),
        callbacks=[early_stopping, reduce_lr],
        verbose=1
    )

print("\nEvaluating Improved Model on Test Set...")
test_loss, test_acc = model.evaluate(X_test_scaled, y_test, verbose=1)
print(f"Improved Test Accuracy: {test_acc:.4f}")
