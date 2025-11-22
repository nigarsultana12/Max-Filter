import numpy as np 
from PIL import Image 
import matplotlib.pyplot as plt 
def max_filter(image, kernel_size=3): 
if image.ndim == 3: 
image = np.dot(image[..., :3], [0.2989, 0.587, 0.114]) 
height, width = image.shape 
output = np.copy(image) 
pad = kernel_size // 2 
padded = np.pad(image, pad, mode='constant', constant_values=0) 
for i in range(height): 
for j in range(width): 
region = padded[i:i + kernel_size, j:j + kernel_size] 
output[i, j] = np.max(region) 
return output 
def apply_max_filter(image_path, kernel_size=3): 
img = Image.open(image_path) 
img_array = np.array(img) 
filtered = max_filter(img_array, kernel_size) 
plt.subplot(1, 2, 1) 
plt.title("Original Image") 
plt.imshow(img_array, cmap='gray') 
plt.axis("off") 
plt.subplot(1, 2, 2) 
plt.title(f"Max Filter ({kernel_size}x{kernel_size})") 
plt.imshow(filtered, cmap='gray') 
plt.axis("off") 
plt.show() 
image_path = "Image Path" 
apply_max_filter(image_path, kernel_size=3)
