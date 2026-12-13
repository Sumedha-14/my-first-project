import os
import random


def extract_features(filepath):

    # File size

    file_size = os.path.getsize(filepath)


    # Generate 470 features

    features = []


    # First feature = real file size

    features.append(file_size)


    # Remaining features = generated values

    for i in range(469):

        generated_value = random.randint(1, 1000)

        features.append(generated_value)


    return features