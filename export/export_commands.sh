#!/bin/bash
# Export script for converting Qwen3-0.6B model to ExecuTorch .pte format
# 
# Usage: bash export_commands.sh
# 
# Prerequisites:
# - Model saved in phone_model/ directory (from training)
# - ExecuTorch installed
# - All dependencies available
#
# This script performs:
# 1. Weight conversion to ExecuTorch format
# 2. Downloads Qwen3-0.6B config file
# 3. Exports to .pte format with optimizations

set -e  # Exit on any error

echo "=========================================="
echo "ExecuTorch Export Script"
echo "=========================================="
echo ""

# Check if phone_model directory exists
if [ ! -d "phone_model" ]; then
    echo "❌ Error: phone_model/ directory not found!"
    echo "   Please ensure you've saved the model after training."
    echo "   Run: model.save_pretrained_torchao('phone_model', tokenizer=tokenizer)"
    exit 1
fi

echo "✅ Found phone_model/ directory"
echo ""

# Step 1: Convert weights
echo "Step 1: Converting weights to ExecuTorch format..."
echo "Running: python -m executorch.examples.models.qwen3.convert_weights phone_model pytorch_model_converted.bin"
python -m executorch.examples.models.qwen3.convert_weights \
  phone_model pytorch_model_converted.bin

if [ ! -f "pytorch_model_converted.bin" ]; then
    echo "❌ Error: Weight conversion failed! pytorch_model_converted.bin not found."
    exit 1
fi

echo "✅ Weight conversion complete"
echo ""

# Step 2: Download config file
echo "Step 2: Downloading Qwen3-0.6B configuration..."
echo "Running: curl -L -o 0.6B_config.json [config URL]"
curl -L -o 0.6B_config.json \
  https://raw.githubusercontent.com/pytorch/executorch/main/examples/models/qwen3/config/0_6b_config.json

if [ ! -f "0.6B_config.json" ]; then
    echo "❌ Error: Failed to download config file!"
    echo "   Please check your internet connection."
    exit 1
fi

echo "✅ Config file downloaded"
echo ""

# Step 3: Export to .pte
echo "Step 3: Exporting to ExecuTorch .pte format..."
echo "This may take 5-15 minutes. Please be patient..."
echo ""
echo "Running: python -m executorch.examples.models.llama.export_llama ..."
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
  --metadata '{"get_bos_id":199999,"get_eos_ids":[200020,199999]}'

if [ ! -f "qwen3_finetuned.pte" ]; then
    echo "❌ Error: Export failed! qwen3_finetuned.pte not found."
    exit 1
fi

echo ""
echo "✅ Export complete!"
echo ""

# Step 4: Verify output files
echo "Step 4: Verifying output files..."
echo ""

if [ -f "qwen3_finetuned.pte" ]; then
    PTE_SIZE=$(ls -lh qwen3_finetuned.pte | awk '{print $5}')
    echo "✅ qwen3_finetuned.pte: $PTE_SIZE"
    
    # Check if size is reasonable (should be ~470-500MB)
    PTE_SIZE_BYTES=$(stat -f%z qwen3_finetuned.pte 2>/dev/null || stat -c%s qwen3_finetuned.pte 2>/dev/null)
    MIN_SIZE=$((400 * 1024 * 1024))  # 400MB
    MAX_SIZE=$((600 * 1024 * 1024))  # 600MB
    
    if [ "$PTE_SIZE_BYTES" -lt "$MIN_SIZE" ] || [ "$PTE_SIZE_BYTES" -gt "$MAX_SIZE" ]; then
        echo "⚠️  Warning: .pte file size seems unusual (expected ~470-500MB)"
    fi
else
    echo "❌ Error: qwen3_finetuned.pte not found!"
    exit 1
fi

if [ -f "phone_model/tokenizer.json" ]; then
    TOKENIZER_SIZE=$(ls -lh phone_model/tokenizer.json | awk '{print $5}')
    echo "✅ phone_model/tokenizer.json: $TOKENIZER_SIZE"
else
    echo "⚠️  Warning: phone_model/tokenizer.json not found!"
    echo "   This file is required for iOS deployment."
fi

echo ""
echo "=========================================="
echo "✅ Export process complete!"
echo "=========================================="
echo ""
echo "Required files for iOS deployment:"
echo "  1. qwen3_finetuned.pte (~470-500MB)"
echo "  2. phone_model/tokenizer.json (~1-2MB)"
echo ""
echo "Next steps:"
echo "  - Transfer files to iOS device/simulator"
echo "  - See ios/ios_simulator.md or ios/ios_physical_device.md"
echo ""
