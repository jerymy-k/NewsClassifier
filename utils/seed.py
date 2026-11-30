
# utils/seed.py

import os
import random
import numpy as np
import tensorflow as tf


def set_seed(seed=42):
    """
    Set random seeds for reproducible experiments.
    """

    os.environ["PYTHONHASHSEED"] = str(seed)

    # Python
    random.seed(seed)

    # NumPy
    np.random.seed(seed)

    # TensorFlow
    tf.keras.utils.set_random_seed(seed)

    # TensorFlow deterministic operations
    tf.config.experimental.enable_op_determinism()

    print(f"All seeds fixed to {seed}")

    
