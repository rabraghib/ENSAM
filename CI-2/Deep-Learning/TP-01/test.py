import tensorflow as tf

print("Num GPUs Available: ", len(tf.config.list_physical_devices('GPU')))

if len(tf.config.list_physical_devices('GPU')) > 0:
    print("Success! TensorFlow is talking to your NVIDIA GPU.")
else:
    print("GPU not found. Check your WSL NVIDIA driver linkage.")