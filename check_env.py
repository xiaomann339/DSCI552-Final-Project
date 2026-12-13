import os
os.environ["KERAS_BACKEND"] = "torch"
import torch, keras
print("torch 版本:", torch.__version__)
print("keras 版本:", keras.__version__)
print("Keras 后端:", keras.backend.backend())
print("MPS 可用:", torch.backends.mps.is_available())
x = keras.ops.ones((2, 2))
print("Keras 张量所在设备:", x.device)
