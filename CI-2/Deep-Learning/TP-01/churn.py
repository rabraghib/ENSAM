import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# 1. Load the dataset
df = pd.read_csv('Churn_Modelling_.csv')

# 2. Preprocess the data
# Drop columns that have no predictive power for churn
X = df.drop(['RowNumber', 'CustomerId', 'Surname', 'Exited'], axis=1)
y = df['Exited']

# One-hot encode categorical variables (Geography and Gender)
X = pd.get_dummies(X, columns=['Geography', 'Gender'], drop_first=True)

# Split the dataset into training and testing sets (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Feature Scaling is required for Deep Learning models to converge faster
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 3. Build a simple Deep Learning model (Few layers)
model = Sequential([
    # Input layer and first hidden layer with 16 neurons
    Dense(16, activation='relu', input_shape=(X_train_scaled.shape[1],)),

    # Second hidden layer with 8 neurons
    Dense(8, activation='relu'),

    # Output layer with 1 neuron (sigmoid activation for binary classification)
    Dense(1, activation='sigmoid')
])

# 4. Compile the model
model.compile(optimizer='adam',
              loss='binary_crossentropy',
              metrics=['accuracy'])

# 5. Train the model
print("Training model...")
history = model.fit(X_train_scaled, y_train,
                    epochs=20,
                    batch_size=32,
                    validation_split=0.2,  # Use 20% of training data for validation
                    verbose=1)

# 6. Evaluate the model on the unseen test set
loss, accuracy = model.evaluate(X_test_scaled, y_test, verbose=0)
print(f"\nTest Accuracy: {accuracy:.4f}")