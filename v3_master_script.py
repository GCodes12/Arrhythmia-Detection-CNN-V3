
import os
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models

# Godzilla V3 Master Script (128x128)
IMG_SIZE = (128, 128)
BATCH_SIZE = 32

def build_v3_model():
    model = models.Sequential([
        layers.Conv2D(32, (3, 3), activation='relu', input_shape=(128, 128, 1)),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(128, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.GlobalAveragePooling2D(),
        layers.Dense(256, activation='relu'),
        layers.Dropout(0.5),
        layers.Dense(5, activation='softmax')
    ])
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    return model

if __name__ == "__main__":
    print("🚀 Godzilla V3 Script Ready for 128x128 Scalograms.")
    model = build_v3_model()
    model.summary()
