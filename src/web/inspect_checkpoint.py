import torch
import os

path = 'SwinIR/model_zoo/swinir/10000_optimizerG.pth'
if not os.path.exists(path):
    print(f"File not found: {path}")
else:
    try:
        checkpoint = torch.load(path, map_location='cpu')
        print(f"Keys in checkpoint: {list(checkpoint.keys())}")
    except Exception as e:
        print(f"Error loading checkpoint: {e}")
