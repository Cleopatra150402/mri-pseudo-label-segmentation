# Environment setup checklist

Before installing CUDA-dependent packages, record:
1. Windows version.
2. NVIDIA GPU model.
3. NVIDIA driver version (`nvidia-smi`).
4. Available VRAM.
5. Available disk space.

Then choose a compatible Python, PyTorch, CUDA runtime, and nnU-Net v2 installation. Do not guess CUDA/PyTorch versions before checking the GPU and driver.

Suggested first checks in PowerShell:
```powershell
nvidia-smi
python --version
git --version
```
