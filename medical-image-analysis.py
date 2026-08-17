import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter



np.random.seed(42)

size = 256
y, x = np.mgrid[-1:1:complex(size), -1:1:complex(size)]


brain = ((x / 0.8) ** 2 + (y / 0.9) ** 2) <= 

region1 = np.exp(-(((x + 0.2) / 0.35) ** 2 +
                   ((y + 0.05) / 0.45) ** 2))

region2 = np.exp(-(((x - 0.2) / 0.3) ** 2 +
                   ((y - 0.1) / 0.4) ** 2))

image = (0.15 * brain +
         0.45 * region1 * brain +
         0.35 * region2 * brain)


noise = np.random.normal(0, 0.08, image.shape)
noisy_image = np.clip(image + noise * brain, 0, 1)


filtered_image = gaussian_filter(noisy_image, sigma=1.5)


sx = sobel(filtered_image, axis=0)
sy = sobel(filtered_image, axis=1)

edges = np.sqrt(sx**2 + sy**2)
edges = edges / edges.max()


fig, axes = plt.subplots(1, 3, figsize=(12, 4))

axes[0].imshow(noisy_image, cmap="gray")
axes[0].set_title("Original Image")
axes[0].axis("off")

axes[1].imshow(filtered_image, cmap="gray")
axes[1].set_title("Gaussian Filtering")
axes[1].axis("off")

axes[2].imshow(edges, cmap="gray")
axes[2].set_title("Sobel Edge Detection")
axes[2].axis("off")

plt.tight_layout()
plt.show()
