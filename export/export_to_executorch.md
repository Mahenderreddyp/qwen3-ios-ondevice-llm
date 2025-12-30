# Exporting to ExecuTorch (.pte) Format

This guide covers the process of exporting your fine-tuned Qwen3-0.6B model to ExecuTorch's `.pte` format, which is optimized for on-device inference on iOS.

---

## Overview

The export process converts your PyTorch model (saved in TorchAO format) into an ExecuTorch `.pte` file that can run efficiently on mobile devices. This involves:

1. **Saving the trained model** in TorchAO format
2. **Converting weights** to ExecuTorch-compatible format
3. **Applying optimizations** (XNNPACK, KV cache, etc.)
4. **Generating the `.pte` file** ready for iOS deployment

**Expected Time:** 5-15 minutes (depending on system resources)

---

## Prerequisites

Before starting the export process, ensure you have:

- ✅ **Completed training** - Model has been fine-tuned and saved
- ✅ **Model saved in TorchAO format** - Located in `phone_model/` directory
- ✅ **All dependencies installed:**
  - `executorch` - ExecuTorch runtime and tools
  - `torchao==0.14.0` - TorchAO for model saving
  - `transformers==4.56.2` - For tokenizer handling
  - `pytorch_tokenizers` - Tokenizer support

- ✅ **Sufficient disk space:**
  - ~500MB for intermediate files
  - ~500MB for final `.pte` file
  - ~1GB total recommended

- ✅ **Network access** (for downloading config file)

---

## Step-by-Step Export Process

### Step 1: Save Trained Model

After training completes, save the model in TorchAO format:

```python
model.save_pretrained_torchao("phone_model", tokenizer=tokenizer)
print("Model saved to phone_model/")
```

This creates a directory structure:
```
phone_model/
├── model.safetensors    # Model weights
├── tokenizer.json       # Tokenizer configuration
├── config.json          # Model configuration
└── ...                  # Other model files
```

**Verify:** Check that `phone_model/` directory exists and contains the files.

---

### Step 2: Convert Weights to ExecuTorch Format

Convert the TorchAO model weights to ExecuTorch-compatible format:

```bash
python -m executorch.examples.models.qwen3.convert_weights \
  phone_model pytorch_model_converted.bin
```

**What this does:**
- Reads model weights from `phone_model/`
- Converts to ExecuTorch's internal weight format
- Saves as `pytorch_model_converted.bin`

**Expected output:**
- File `pytorch_model_converted.bin` created (~400-450MB)
- No error messages

**Troubleshooting:**
- If you see "Module not found", ensure ExecuTorch is properly installed
- If conversion fails, check that `phone_model/` contains valid model files
- Verify you're using the correct model variant (qwen3_0_6b)

---

### Step 3: Download Model Configuration

Download the Qwen3-0.6B configuration file from ExecuTorch repository:

```bash
curl -L -o 0.6B_config.json \
  https://raw.githubusercontent.com/pytorch/executorch/main/examples/models/qwen3/config/0_6b_config.json
```

**What this does:**
- Downloads the official Qwen3-0.6B configuration
- Contains model architecture parameters (layers, hidden size, etc.)
- Required for proper model export

**Expected output:**
- File `0.6B_config.json` created (~1-2KB)
- JSON file with model configuration

**Alternative:** If the URL changes, you can find the config in the ExecuTorch repository:
- Path: `examples/models/qwen3/config/0_6b_config.json`

---

### Step 4: Export to .pte Format

This is the main export step that creates the mobile-optimized `.pte` file:

```bash
python -m executorch.examples.models.llama.export_llama \
  --model qwen3_0_6b \
  --checkpoint pytorch_model_converted.bin \
  --params 0.6B_config.json \
  --output_name qwen3_finetuned.pte \
  -kv --use_sdpa_with_kv_cache \
  -X --xnnpack-extended-ops \
  --max_context_length 1024 \
  --max_seq_length 128 \
  --dtype fp32 \
  --metadata '{"get_bos_id":199999, "get_eos_ids":[200020,199999]}'
```

**Command Parameters Explained:**

| Parameter | Value | Description |
|-----------|-------|-------------|
| `--model` | `qwen3_0_6b` | Model variant identifier |
| `--checkpoint` | `pytorch_model_converted.bin` | Converted weight file from Step 2 |
| `--params` | `0.6B_config.json` | Model configuration file |
| `--output_name` | `qwen3_finetuned.pte` | Output `.pte` filename |
| `-kv` / `--use_sdpa_with_kv_cache` | - | Enable KV cache for efficient attention |
| `-X` / `--xnnpack-extended-ops` | - | Enable XNNPACK CPU optimizations |
| `--max_context_length` | `1024` | Maximum context window size |
| `--max_seq_length` | `128` | Maximum generation length |
| `--dtype` | `fp32` | Data type (fp32 for best quality) |
| `--metadata` | JSON string | BOS/EOS token IDs for Qwen3 |

**What this does:**
- Loads converted weights and configuration
- Applies XNNPACK optimizations for CPU inference
- Sets up KV cache for efficient attention computation
- Generates optimized `.pte` file for mobile deployment

**Expected output:**
- File `qwen3_finetuned.pte` created (~470-500MB)
- Progress messages during export
- Completion message when done

**Time:** This step takes 5-15 minutes. Be patient!

---

### Step 5: Verify Output Files

Check that all required files are present and have correct sizes:

```bash
# Check .pte file
ls -lh qwen3_finetuned.pte

# Check tokenizer
ls -lh phone_model/tokenizer.json
```

**Expected results:**
- `qwen3_finetuned.pte`: ~470-500MB
- `phone_model/tokenizer.json`: ~1-2MB

**If files are missing or wrong size:**
- Re-run the export process
- Check for error messages in previous steps
- Verify disk space is sufficient

---

## Using the Export Script

For convenience, you can use the provided shell script:

```bash
# Make script executable (if needed)
chmod +x export/export_commands.sh

# Run the export script
bash export/export_commands.sh
```

**Note:** The script assumes:
- You're in the directory containing `phone_model/`
- All dependencies are installed
- Network access is available

---

## Complete Export Workflow

Here's the complete workflow from training to export:

```python
# 1. After training completes
model.save_pretrained_torchao("phone_model", tokenizer=tokenizer)

# 2. Convert weights (via command line or subprocess)
# python -m executorch.examples.models.qwen3.convert_weights phone_model pytorch_model_converted.bin

# 3. Download config (via command line or subprocess)
# curl -L -o 0.6B_config.json https://raw.githubusercontent.com/pytorch/executorch/main/examples/models/qwen3/config/0_6b_config.json

# 4. Export to .pte (via command line or subprocess)
# python -m executorch.examples.models.llama.export_llama --model qwen3_0_6b --checkpoint pytorch_model_converted.bin --params 0.6B_config.json --output_name qwen3_finetuned.pte -kv --use_sdpa_with_kv_cache -X --xnnpack-extended-ops --max_context_length 1024 --max_seq_length 128 --dtype fp32 --metadata '{"get_bos_id":199999, "get_eos_ids":[200020,199999]}'

# 5. Verify files
# ls -lh qwen3_finetuned.pte
# ls -lh phone_model/tokenizer.json
```

The training script (`training/ios_phone_finetune.py`) includes all these steps automatically.

---

## Understanding the Export Process

### What Happens During Export?

1. **Weight Conversion:**
   - PyTorch weights → ExecuTorch internal format
   - Ensures compatibility with mobile runtime

2. **Optimization Pass:**
   - XNNPACK optimizations for CPU inference
   - Operator fusion for reduced overhead
   - Memory layout optimization

3. **KV Cache Setup:**
   - Pre-allocates attention cache structures
   - Enables efficient autoregressive generation
   - Reduces redundant computation

4. **Metadata Embedding:**
   - Adds BOS/EOS token information
   - Includes model configuration
   - Stores generation parameters

### Why XNNPACK?

XNNPACK is a highly optimized library for neural network inference on CPU:
- **Efficient operators:** Optimized matrix multiplications, convolutions, etc.
- **SIMD acceleration:** Uses CPU vector instructions
- **Memory efficient:** Optimized memory access patterns
- **Cross-platform:** Works on iOS, Android, and other platforms

### Why KV Cache?

KV (Key-Value) cache stores attention states:
- **Avoids recomputation:** Previous tokens' attention states are cached
- **Faster generation:** Only compute attention for new tokens
- **Memory trade-off:** Uses more memory but much faster inference

---

## Troubleshooting

### Export Takes Too Long (>30 minutes)

**Possible causes:**
- System under heavy load
- Insufficient CPU/RAM
- Disk I/O bottlenecks

**Solutions:**
- Close other applications
- Check system resources (CPU, memory, disk)
- Ensure sufficient free disk space
- Try reducing `max_context_length` if needed

### "Module not found" Errors

**Error:** `ModuleNotFoundError: No module named 'executorch'`

**Solution:**
```bash
pip install executorch
# Or if using specific version:
pip install executorch==<version>
```

**Error:** `ModuleNotFoundError: No module named 'executorch.examples'`

**Solution:**
- Ensure you installed ExecuTorch from source or with examples
- Check ExecuTorch installation includes examples

### Weight Conversion Fails

**Error:** "Failed to load model weights"

**Solutions:**
- Verify `phone_model/` directory exists and contains files
- Check that model was saved correctly after training
- Ensure model format is TorchAO (not standard PyTorch)

### Config Download Fails

**Error:** "Failed to download config file" or network error

**Solutions:**
- Check internet connection
- Try downloading manually:
  ```bash
  curl -L -o 0.6B_config.json https://raw.githubusercontent.com/pytorch/executorch/main/examples/models/qwen3/config/0_6b_config.json
  ```
- If URL changed, find correct path in ExecuTorch repository

### .pte File is Wrong Size

**Problem:** File is much smaller (<100MB) or much larger (>1GB)

**Possible causes:**
- Export process didn't complete
- Wrong model variant
- Corrupted export

**Solutions:**
- Re-run export process
- Check for error messages
- Verify model checkpoint is correct
- Ensure all steps completed successfully

### Metadata JSON Error

**Error:** "Invalid metadata format" or JSON parsing error

**Solution:**
- Ensure metadata JSON is properly escaped
- Check BOS/EOS IDs are correct for Qwen3:
  - BOS ID: `199999`
  - EOS IDs: `[200020, 199999]`
- Use single quotes around JSON in command line

---

## Verification Checklist

Before deploying to iOS, verify:

- [ ] `qwen3_finetuned.pte` exists and is ~470-500MB
- [ ] `phone_model/tokenizer.json` exists and is ~1-2MB
- [ ] Export completed without errors
- [ ] Files are in accessible location
- [ ] Ready to transfer to iOS device/simulator

---

## Next Steps

After successful export:

1. **Transfer files to iOS:**
   - See [`../ios/ios_simulator.md`](../ios/ios_simulator.md) for simulator deployment
   - See [`../ios/ios_physical_device.md`](../ios/ios_physical_device.md) for device deployment

2. **Test on device:**
   - Load model in etLLM app
   - Verify inference works correctly
   - Check performance metrics

3. **Optimize if needed:**
   - Adjust `max_context_length` for memory constraints
   - Adjust `max_seq_length` for generation limits
   - Experiment with different optimization flags

---

## Advanced Options

### Custom Context Length

To change context window size:

```bash
# For smaller context (saves memory)
--max_context_length 512

# For larger context (uses more memory)
--max_context_length 2048
```

**Trade-offs:**
- Smaller context = less memory, faster inference, shorter conversations
- Larger context = more memory, slower inference, longer conversations

### Custom Generation Length

To change maximum output length:

```bash
# Shorter outputs
--max_seq_length 64

# Longer outputs
--max_seq_length 256
```

**Trade-offs:**
- Shorter = faster generation, less memory
- Longer = slower generation, more memory

### Different Data Types

Currently using `fp32` for best quality. Other options (if supported):
- `fp16`: Half precision (smaller file, may have quality loss)
- `int8`: Quantized (much smaller, requires quantization setup)

**Note:** QAT models are already quantized, so `fp32` here refers to the export format, not the model weights.

---

## Additional Resources

- **ExecuTorch Documentation:** [github.com/pytorch/executorch](https://github.com/pytorch/executorch)
- **ExecuTorch Examples:** [github.com/pytorch/executorch/tree/main/examples](https://github.com/pytorch/executorch/tree/main/examples)
- **Qwen3 Model Card:** [huggingface.co/Qwen/Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B)
- **XNNPACK Documentation:** [github.com/google/XNNPACK](https://github.com/google/XNNPACK)

---

## Summary

The export process converts your fine-tuned model into a mobile-optimized format:

1. ✅ Save model in TorchAO format
2. ✅ Convert weights to ExecuTorch format
3. ✅ Download model configuration
4. ✅ Export with optimizations to `.pte` file
5. ✅ Verify output files

**Time:** 5-15 minutes  
**Output:** `qwen3_finetuned.pte` + `tokenizer.json`  
**Ready for:** iOS deployment

For issues, see the troubleshooting section above or check [`../ios/common_issues.md`](../ios/common_issues.md).
