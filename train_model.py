import tensorflow as tf

# Dummy model (example only)
model = tf.keras.Sequential([
    tf.keras.layers.Flatten(input_shape=(224, 224, 3)),
    tf.keras.layers.Dense(128, activation='relu'),
    tf.keras.layers.Dense(4, activation='softmax')
])

model.compile(optimizer='adam', loss='categorical_crossentropy')

print("Model ready (not trained yet)")

model.save("model/plant_model.keras")
print("Model saved successfully")