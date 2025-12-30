# Fine-Tuning & Deploying a Small LLM on iPhone (Qwen3-0.6B)

<div align="center">

### Built With

<a href="https://github.com/unslothai/unsloth">
  <img src="https://img.shields.io/badge/Unsloth-FF6B6B?style=for-the-badge&logo=github&logoColor=white" alt="Unsloth">
</a>
<a href="https://github.com/pytorch/executorch">
  <img src="https://img.shields.io/badge/ExecuTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="ExecuTorch">
</a>
<a href="https://huggingface.co/Qwen/Qwen3-0.6B">
  <img src="https://img.shields.io/badge/Qwen3--0.6B-FFD700?style=for-the-badge&logo=huggingface&logoColor=black" alt="Qwen3">
</a>
<a href="https://pytorch.org/">
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch">
</a>
<a href="https://developer.apple.com/ios/">
  <img src="https://img.shields.io/badge/iOS-000000?style=for-the-badge&logo=apple&logoColor=white" alt="iOS">
</a>
<a href="https://huggingface.co/">
  <img src="https://img.shields.io/badge/HuggingFace-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="HuggingFace">
</a>

<br>

<a href="https://www.python.org/">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
</a>
<a href="https://swift.org/">
  <img src="https://img.shields.io/badge/Swift-FA7343?style=for-the-badge&logo=swift&logoColor=white" alt="Swift">
</a>
<a href="https://colab.research.google.com/">
  <img src="https://img.shields.io/badge/Google_Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Google Colab">
</a>

</div>

---

This repository provides a **complete, production-ready pipeline** to fine-tune and deploy a small language model (Qwen3-0.6B) that runs entirely on-device on iPhone. No cloud APIs, no server dependencies—just pure on-device inference with full privacy and offline capability.

> **📓 Original Unsloth Notebook:** This project is based on the [Unsloth Qwen3 Phone Deployment notebook](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_(0_6B)-Phone_Deployment.ipynb). This repository provides an enhanced, documented version with comprehensive guides for iOS deployment.

## What This Project Does

This repo demonstrates an **end-to-end pipeline** that:
- Fine-tunes **Qwen3-0.6B** using **Unsloth** with **QAT (Quantization-Aware Training) phone-deployment mode**
- Exports the model to **ExecuTorch `.pte` format** optimized for mobile devices
- Runs the model **fully on-device on iPhone** (offline, private, no API calls)
- Achieves production-quality performance suitable for real-world applications

✅ **Verified Performance:** ~35–40 tokens/sec on iOS devices (device-dependent)  
✅ **Output Artifacts:** `.pte` model file + `tokenizer.json` for the ExecuTorch **etLLM** demo app  
✅ **Privacy-First:** All inference happens locally—no data leaves your device

<div align="center">
  <img src="screenshots/model_inference_ios.png" alt="On-device inference" width="600">
</div>

---
## What You'll Build

### Final Artifacts

After completing this pipeline, you'll have:

- **`qwen3_finetuned.pte`** (≈ 470–500MB)
  - ExecuTorch-optimized model file ready for iOS deployment
  - Contains the quantized, fine-tuned model weights
  - Optimized with XNNPACK for efficient CPU inference
  
- **`tokenizer.json`**
  - Tokenizer configuration compatible with the ExecuTorch runtime
  - Required for text encoding/decoding during inference

<div align="center">
  <img src="screenshots/model_files_ios.png" alt="Model files" width="600">
</div>

### Complete Pipeline Overview

The pipeline consists of five main stages:

1. **Dataset Preparation** (HuggingFace Dataset)
   - Load and format instruction-following datasets (UltraChat 200K or Alpaca)
   - Convert to Qwen3 chat template format
   - Shuffle and prepare for training

2. **QAT Fine-Tuning** (Unsloth with phone-deployment mode)
   - Load Qwen3-0.6B base model
   - Apply quantization-aware training (QAT) optimized for mobile deployment
   - Fine-tune on instruction-following data using SFT (Supervised Fine-Tuning)
   - Training typically takes 30-60 minutes on a T4 GPU

3. **Model Export** (ExecuTorch conversion)
   - Convert PyTorch model weights to ExecuTorch format
   - Apply XNNPACK optimizations for CPU acceleration
   - Generate `.pte` file with KV cache support
   - Export process takes ~5-15 minutes

4. **iOS Integration** (etLLM demo app)
   - Load `.pte` and `tokenizer.json` into ExecuTorch runtime
   - Configure model parameters and inference settings
   - Set up chat interface for on-device interaction

5. **On-Device Inference** (iPhone/Simulator)
   - Run inference entirely on-device
   - No network required—fully offline operation
   - Real-time token generation at ~35-40 tokens/sec

---

## Why This Matters

### The Current State of Mobile LLMs

Most LLM demonstrations and applications still rely on:
- **Cloud inference** — sending user data to remote servers
- **Server-side GPUs** — expensive infrastructure requirements
- **Heavy models** — unsuitable for edge devices due to size and compute constraints
- **Network dependency** — requires constant internet connectivity
- **Privacy concerns** — user conversations processed on external servers

### What This Project Demonstrates

This project proves that **real, production-quality LLMs can run entirely locally on mobile phones**, opening doors for:

- **🔒 Privacy-Preserving Assistants**
  - User conversations never leave the device
  - No data collection or logging
  - GDPR and privacy regulation compliant by design

- **📴 Offline AI Capabilities**
  - Full functionality without internet connection
  - Works in areas with poor connectivity
  - No dependency on cloud service availability

- **⚡ Low-Latency Mobile Agents**
  - Sub-second response times without network overhead
  - Real-time interaction without API rate limits
  - Consistent performance regardless of server load

- **🚀 Edge-First ML Products**
  - Reduced infrastructure costs (no cloud compute needed)
  - Scalable to millions of users without server scaling
  - New possibilities for mobile-first AI applications

- **💰 Cost-Effective Deployment**
  - No per-request API costs
  - No server maintenance overhead
  - One-time model deployment, unlimited usage

---


## Model Details

### Technical Specifications

| Item | Value | Notes |
|-----|------|-------|
| **Base Model** | Qwen3-0.6B | 600M parameter transformer model from Qwen team |
| **Architecture** | Transformer (decoder-only) | GPT-style autoregressive language model |
| **Fine-Tuning Method** | Full fine-tuning | All parameters updated (not LoRA/PEFT) |
| **Quantization** | QAT (phone-deployment) | INT8/INT4 quantization-aware training via Unsloth |
| **Training Dataset** | UltraChat 200K (subset) | 50K samples for instruction-following |
| **Max Sequence Length** | 1024 tokens | Context window for training and inference |
| **Max Generation Length** | 128 tokens | Output length limit for inference |
| **Runtime** | ExecuTorch | Meta's mobile-optimized PyTorch runtime |
| **Optimizations** | XNNPACK + KV Cache | CPU acceleration and efficient attention |
| **Target Device** | iOS Simulator / iPhone | Tested on iPhone 13+ and simulators |
| **Throughput** | ~35–40 tokens/sec | Device-dependent (measured on iPhone 13 Pro) |
| **Model Size** | ~470–500MB | Quantized `.pte` file size |
| **Memory Usage** | ~1.5–2GB RAM | Peak memory during inference |

### Why Qwen3-0.6B?

- **Small but Capable:** 600M parameters provide good quality while fitting mobile constraints
- **Efficient Architecture:** Optimized for edge deployment from the ground up
- **Multilingual Support:** Strong performance across multiple languages
- **Active Development:** Well-maintained by the Qwen team with regular updates

### Quantization Strategy

The **QAT (Quantization-Aware Training) phone-deployment** mode from Unsloth:
- Trains the model with quantization constraints from the start
- Results in better quality than post-training quantization
- Optimized specifically for mobile CPU inference
- Balances model size and performance for edge devices

<div align="center">
  <img src="screenshots/logs_ios.png" alt="Performance logs" width="600">
</div>

---

## Table of Contents

- [What This Project Does](#what-this-project-does)
- [What You'll Build](#what-youll-build)
- [Why This Matters](#why-this-matters)
- [Model Details](#model-details)
- [Quick Start Guide](#quick-start-guide)
- [Repository Structure](#repository-structure)
- [Important Notes & Gotchas](#important-notes--gotchas)
- [Technical Deep Dive](#technical-deep-dive)
- [Credits & Acknowledgments](#credits--acknowledgments)

---

## Quick Start Guide

### Prerequisites

Before starting, ensure you have:

**For Training (Colab):**
- Google Colab account (free tier with T4 GPU access)
- Basic familiarity with Python and Jupyter notebooks
- ~2-3 hours for complete training and export process

**For iOS Deployment:**
- macOS with Xcode 15+ installed
- For Simulator: No paid account needed
- For Physical Device: Paid Apple Developer account ($99/year)
- **ExecuTorch etLLM demo app** — Clone from [ExecuTorch repository](https://github.com/pytorch/executorch)
  - Path: `examples/demo-apps/etLLM/`
  - See [ExecuTorch iOS Examples](https://github.com/pytorch/executorch/tree/main/examples/demo-apps/etLLM) for setup instructions

### A) Fine-Tune in Google Colab (Recommended)

The training process is optimized for Google Colab's free T4 GPU tier. Follow these steps:

#### Step 1: Set Up Colab Environment

**Option A: Use Our Script (Recommended)**
1. Open [Google Colab](https://colab.research.google.com/)
2. Upload `training/ios_phone_finetune.py` or copy its contents
3. Go to **Runtime → Change runtime type**
4. Select **T4 GPU** as the hardware accelerator
5. Ensure Python 3.10+ is selected

**Option B: Use Original Unsloth Notebook**
- Open the [Unsloth Qwen3 Phone Deployment notebook](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_(0_6B)-Phone_Deployment.ipynb) directly
- Follow the notebook cells (our script is based on this)
- The notebook includes additional explanations and visualizations

#### Step 2: Run Training Script

You can use either:
- **Notebook format:** Convert the Python script to `.ipynb` format
- **Python script:** Run directly in Colab cells

The script will:
- Install all required dependencies (Unsloth, ExecuTorch, etc.)
- Load Qwen3-0.6B base model with QAT phone-deployment mode
- Download and format UltraChat 200K dataset (50K sample subset)
- Train for 200 steps (~30-60 minutes on T4)
- Export to ExecuTorch `.pte` format (~5-15 minutes)
- Generate both required files

#### Step 3: Download Artifacts

After training completes, download these two files:
- **`qwen3_finetuned.pte`** (~470-500MB) — The quantized model file
- **`phone_model/tokenizer.json`** — Tokenizer configuration

The script includes automatic download functionality. If not, use Colab's file browser or `files.download()`.

**Expected Timeline:**
- Dependency installation: ~5-10 minutes
- Model loading: ~2-3 minutes
- Dataset preparation: ~5 minutes
- Training (200 steps): ~30-60 minutes
- Export to `.pte`: ~5-15 minutes
- **Total: ~1.5-2 hours**

### B) Deploy to iOS

Once you have the `.pte` and `tokenizer.json` files, choose your deployment method:

#### Option 1: iOS Simulator (No Paid Account Required)

Perfect for testing and development. See detailed instructions in [`ios/ios_simulator.md`](ios/ios_simulator.md).

**Quick Steps:**
1. Build the ExecuTorch etLLM demo app in Xcode
2. Launch iOS Simulator
3. Open Files app in Simulator
4. Create folder: **On My iPhone → Qwen3test**
5. Copy both `.pte` and `tokenizer.json` to this folder
6. Launch etLLM app and load the model

#### Option 2: Physical iPhone (Requires Paid Developer Account)

For real device testing and production deployment. See [`ios/ios_physical_device.md`](ios/ios_physical_device.md).

**Requirements:**
- Paid Apple Developer account ($99/year)
- iPhone with Developer Mode enabled
- **Increased Memory Limit** capability enabled in Xcode
- USB connection for file transfer

**Quick Steps:**
1. Enable Developer Mode on iPhone (Settings → Privacy & Security)
2. Open Xcode project settings
3. Add **Increased Memory Limit** capability
4. Build and deploy etLLM app to device
5. Transfer files via Finder or Xcode
6. Load model in app

<div align="center">
  <img src="screenshots/files_ios.png" alt="Files setup" width="600">
</div>

---

## Repository Structure

```
qwen3-ios-ondevice-llm/
├── training/
│   ├── ios_phone_finetune.py      # Main training script (Colab-ready)
│   ├── ios_phone_finetune.ipynb   # Jupyter notebook version (optional)
│   ├── dataset_notes.md            # Dataset details and formatting info
│   └── reqirements.txt             # Python dependencies (note: typo in filename)
│
├── export/
│   ├── export_to_executorch.md    # Export process documentation
│   └── export_commands.sh         # ExecuTorch export commands
│
├── ios/
│   ├── ios_simulator.md           # Simulator deployment guide
│   ├── ios_physical_device.md     # Physical device deployment guide
│   └── common_issues.md           # Troubleshooting common problems
│
├── screenshots/
│   ├── model_inference_ios.png    # On-device inference demo
│   ├── model_files_ios.png        # Model file structure
│   ├── logs_ios.png               # Performance logs
│   └── files_ios.png              # File setup in iOS
│
├── README.md                       # This file
└── artifacts/                      # (Not committed) Large model files
```

### Directory Descriptions

- **`training/`** — Contains the complete fine-tuning pipeline
  - `ios_phone_finetune.py`: Main script with Unsloth QAT training and ExecuTorch export (Colab-ready)
  - `ios_phone_finetune.ipynb`: Jupyter notebook version (optional, for interactive use)
  - `dataset_notes.md`: Information about UltraChat dataset and formatting
  - `reqirements.txt`: Python package dependencies (note: filename has typo)

- **`export/`** — ExecuTorch export documentation
  - Step-by-step guide for converting trained models to `.pte` format
  - Shell script with all export commands

- **`ios/`** — iOS deployment guides
  - Separate instructions for simulator and physical device
  - Common troubleshooting tips and solutions

- **`screenshots/`** — Visual proof of on-device inference
  - Screenshots demonstrating the working pipeline
  - Performance metrics and file structure

- **`artifacts/`** — Large model files (not committed to git)
  - `.pte` files are ~500MB and excluded via `.gitignore`
  - Users generate these during training

---

## Important Notes & Gotchas

### Training & Export Considerations

- **QAT Model Testing:** Quantization-aware trained models can behave differently than FP32 models when tested with vanilla PyTorch `generate()`. The real evaluation happens on-device with ExecuTorch runtime. Don't be surprised if Colab inference looks different—trust the on-device results.

- **Export Time:** The ExecuTorch export step takes 5-15 minutes. This is normal—the optimizer is applying XNNPACK transformations and creating the mobile-optimized `.pte` file. Be patient and let it complete.

- **Memory During Training:** On Colab T4, you may see memory warnings. The script uses gradient accumulation to fit within GPU memory. If you increase batch size, reduce `gradient_accumulation_steps` accordingly.

- **Dataset Size:** We use 50K samples from UltraChat for speed. For better results, increase to 100K+ or use the full 200K dataset, but expect longer training times.

### iOS Deployment Considerations

- **Increased Memory Limit:** Physical iPhone deployment **requires** the "Increased Memory Limit" capability, which needs a paid Apple Developer account ($99/year). This is mandatory because the model needs ~1.5-2GB RAM during inference.

- **Simulator File Paths:** The iOS Simulator has a read-only filesystem in most locations. You **must** create a folder in the Files app first (e.g., "On My iPhone → Qwen3test") before copying files. See [`ios/common_issues.md`](ios/common_issues.md) for details.

- **Device Compatibility:** Tested on iPhone 13 and newer. Older devices may have memory constraints. The model requires ~1.5-2GB free RAM during inference.

- **First Load Time:** The first time you load the model in the app, it may take 30-60 seconds. Subsequent loads are faster due to caching.

### Performance Expectations

- **Throughput:** ~35-40 tokens/sec is typical on iPhone 13 Pro. Newer devices (iPhone 14/15) may achieve 40-50 tokens/sec. Older devices may be slower.

- **Latency:** First token latency is typically 200-500ms, then subsequent tokens generate at the throughput rate above.

- **Battery Impact:** Running LLM inference is CPU-intensive. Expect noticeable battery drain during extended use. This is normal for on-device AI workloads.

### Common Issues & Solutions

See [`ios/common_issues.md`](ios/common_issues.md) for detailed troubleshooting, including:
- Read-only filesystem errors in Simulator
- App crashes due to memory limits
- Export taking longer than expected
- Model loading failures

---

## Technical Deep Dive

### Training Pipeline Details

The training script (`training/ios_phone_finetune.py`) implements:

1. **Model Loading with Unsloth:**
   ```python
   model, tokenizer = FastLanguageModel.from_pretrained(
       model_name="unsloth/Qwen3-0.6B",
       max_seq_length=1024,
       full_finetuning=True,
       qat_scheme="phone-deployment",  # INT8/INT4 QAT
   )
   ```

2. **Dataset Formatting:**
   - Loads UltraChat 200K from HuggingFace
   - Converts multi-turn conversations to Qwen3 chat template
   - Shuffles data to avoid order bias

3. **Supervised Fine-Tuning (SFT):**
   - Uses `SFTTrainer` from TRL library
   - AdamW 8-bit optimizer for memory efficiency
   - Linear learning rate schedule
   - 200 training steps (configurable)

4. **Export Pipeline:**
   - Saves model in TorchAO format
   - Converts weights to ExecuTorch format
   - Applies XNNPACK optimizations
   - Generates `.pte` with KV cache support

### ExecuTorch Optimizations

The export process applies several key optimizations:

- **XNNPACK Backend:** CPU-optimized operators for efficient inference
- **KV Cache:** Caches attention keys/values to avoid recomputation
- **Quantization:** INT8/INT4 weights reduce model size and memory
- **Operator Fusion:** Combines operations to reduce overhead

### Model Architecture

Qwen3-0.6B uses a standard transformer decoder architecture:
- **Layers:** ~24 transformer blocks
- **Hidden Size:** 896 dimensions
- **Attention Heads:** 14 heads
- **Vocabulary:** ~152K tokens
- **Position Encoding:** Rotary Position Embedding (RoPE)

## Credits & Acknowledgments

This project builds on excellent open-source work:

- **Unsloth AI** — QAT fine-tuning workflow and optimization tools
  - GitHub: [unslothai/unsloth](https://github.com/unslothai/unsloth)
  - Original Notebook: [Qwen3 Phone Deployment](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_(0_6B)-Phone_Deployment.ipynb)
  - Provides the quantization-aware training framework and phone-deployment QAT scheme

- **Meta ExecuTorch** — Mobile-optimized PyTorch runtime
  - GitHub: [pytorch/executorch](https://github.com/pytorch/executorch)
  - etLLM Demo App: [iOS Demo App](https://github.com/pytorch/executorch/tree/main/examples/demo-apps/etLLM)
  - Enables efficient on-device inference with XNNPACK optimizations

- **Qwen Team** — Base model architecture and weights
  - Model: [Qwen3-0.6B on HuggingFace](https://huggingface.co/Qwen/Qwen3-0.6B)
  - Excellent small model optimized for edge deployment
  - Strong multilingual capabilities

- **HuggingFace** — Dataset and model hosting
  - UltraChat 200K dataset: [HuggingFaceH4/ultrachat_200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k)
  - Model and tokenizer distribution platform

## License & Usage

This repository is provided as-is for educational and research purposes. Please check the licenses of:
- Qwen3 model (check HuggingFace model card)
- ExecuTorch (Apache 2.0)
- Unsloth (check their repository)

## Contributing

Contributions welcome! Areas for improvement:
- Additional dataset support
- Better quantization strategies
- Performance optimizations
- Documentation improvements
- iOS app enhancements

## Support & Questions

For issues specific to:
- **Training:** Check training script comments and [Unsloth documentation](https://github.com/unslothai/unsloth)
- **Export:** See [`export/export_to_executorch.md`](export/export_to_executorch.md)
- **iOS Deployment:** See [`ios/`](ios/) directory guides
- **Common Problems:** See [`ios/common_issues.md`](ios/common_issues.md)

### Additional Resources

- **Unsloth Documentation:** [github.com/unslothai/unsloth](https://github.com/unslothai/unsloth)
- **ExecuTorch Documentation:** [pytorch.org/executorch](https://pytorch.org/executorch/)
- **ExecuTorch Examples:** [github.com/pytorch/executorch/tree/main/examples](https://github.com/pytorch/executorch/tree/main/examples)
- **Qwen3 Model Card:** [huggingface.co/Qwen/Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B)
- **UltraChat Dataset:** [huggingface.co/datasets/HuggingFaceH4/ultrachat_200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k)

---

## FAQ

### Can I use a different model?

Yes! The pipeline can be adapted for other small models. However, you'll need to:
- Update the model name in the training script
- Adjust export commands for the specific model architecture
- Verify ExecuTorch support for your chosen model
- Check that the model fits mobile memory constraints

### Can I run this on Android?

The ExecuTorch `.pte` format works on Android too! You'll need to:
- Use the Android version of the etLLM demo app
- Follow Android-specific deployment instructions
- The model file format is the same

### How do I improve model quality?

- **More training data:** Increase dataset size (100K+ samples)
- **More training steps:** Increase `max_steps` to 500-1000
- **Better dataset:** Use higher quality instruction datasets
- **Hyperparameter tuning:** Adjust learning rate, batch size, etc.

### Can I use LoRA instead of full fine-tuning?

The current script uses full fine-tuning. LoRA can be used but may require:
- Modifying the Unsloth model loading parameters
- Adjusting the export process
- Testing quality vs. full fine-tuning

### How much does this cost?

- **Training:** Free on Google Colab (T4 GPU)
- **iOS Simulator:** Free (no paid account needed)
- **Physical Device:** $99/year for Apple Developer account (required for Increased Memory Limit)

---

## Related Projects

- [Unsloth](https://github.com/unslothai/unsloth) - Fast LLM fine-tuning library
- [ExecuTorch](https://github.com/pytorch/executorch) - PyTorch for mobile and edge
- [Qwen Models](https://huggingface.co/Qwen) - Qwen family of language models