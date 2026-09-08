import torch

def load_file(file):
    # ruleid: AIK_python_unsafe_pytorch
    torch.load(file, weights_only=False)
    # ruleid: AIK_python_unsafe_pytorch
    torch.load(file)
    # ok: AIK_python_unsafe_pytorch
    torch.load(file, weights_only=True)
    # ruleid: AIK_python_unsafe_pytorch
    torch.load("file.pt", weights_only=False)
    # ok: AIK_python_unsafe_pytorch
    torch.load(file) #noopengrep