# -*- coding: utf-8 -*-
"""
Fine-tuning script for Qwen3-0.6B with QAT (Quantization-Aware Training)
Optimized for iOS phone deployment via ExecuTorch.

This script is designed to run in Google Colab with T4 GPU.
For local execution, ensure all dependencies are installed first.
"""

import os
import re
import subprocess
import sys

def run_command(cmd):
    """Run shell command and print output."""
    print(f"Running: {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.stdout:
        print(result.stdout)
    if result.stderr:
        print(result.stderr, file=sys.stderr)
    return result.returncode == 0

# Install dependencies
is_colab = "COLAB_GPU" in os.environ or "COLAB_JUPYTER_IP" in os.environ

if is_colab:
    print("Detected Colab environment. Installing dependencies...")
    import torch
    v = re.match(r"[0-9]{1,}\.[0-9]{1,}", str(torch.__version__)).group(0)
    xformers = "xformers==" + ("0.0.33.post1" if v=="2.9" else "0.0.32.post2" if v=="2.8" else "0.0.29.post3")
    run_command(f"pip install --no-deps bitsandbytes accelerate {xformers} peft trl triton cut_cross_entropy unsloth_zoo")
    run_command('pip install sentencepiece protobuf "datasets==4.3.0" "huggingface_hub>=0.34.0" hf_transfer')
    run_command("pip install --no-deps unsloth")
else:
    print("Not in Colab. Please ensure dependencies are installed:")
    print("  pip install unsloth unsloth_zoo torchao==0.14.0 executorch datasets trl transformers==4.56.2")

run_command("pip install transformers==4.56.2")
run_command("pip install --no-deps trl==0.22.2")
run_command("pip install torchao==0.14.0 executorch pytorch_tokenizers")

from unsloth import FastLanguageModel
import torch

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name="unsloth/Qwen3-0.6B",
    max_seq_length=1024,
    full_finetuning=True,
    qat_scheme="phone-deployment",  # Enables INT8/INT4 quantization-aware training
)

from datasets import load_dataset

# Load UltraChat 200k (50k samples for speed)
dataset = load_dataset("HuggingFaceH4/ultrachat_200k", split="train_sft[:50000]")

def format_chat(example):
    """Convert to Qwen3 chat format"""
    conversation = example["messages"]
    text = tokenizer.apply_chat_template(conversation, tokenize=False)
    return {"text": text}

dataset = dataset.map(format_chat, remove_columns=dataset.column_names)
dataset = dataset.shuffle(seed=42)

print(f"Dataset size: {len(dataset)}")
print(f"Sample:\n{dataset[0]['text'][:500]}")

from trl import SFTTrainer, SFTConfig

trainer = SFTTrainer(
    model=model,
    tokenizer=tokenizer,
    train_dataset=dataset,
    args=SFTConfig(
        dataset_text_field="text",
        per_device_train_batch_size=2,
        gradient_accumulation_steps=4,
        warmup_steps=10,
        max_steps=200,  # Increase for better results (500-1000)
        learning_rate=5e-5,
        logging_steps=10,
        optim="adamw_8bit",
        weight_decay=0.001,
        lr_scheduler_type="linear",
        seed=42,
        report_to="none",
        output_dir="outputs",
    ),
)

print("Starting training...")
trainer.train()
print("Training complete!")

model.save_pretrained_torchao("phone_model", tokenizer=tokenizer)
print("Model saved to phone_model/")

# Convert weights to ExecuTorch format
print("\nConverting weights to ExecuTorch format...")
convert_cmd = 'python -m executorch.examples.models.qwen3.convert_weights "phone_model" pytorch_model_converted.bin'
if not run_command(convert_cmd):
    print("Error: Weight conversion failed!")
    sys.exit(1)

# Download config file
print("\nDownloading Qwen3-0.6B config...")
config_url = "https://raw.githubusercontent.com/pytorch/executorch/main/examples/models/qwen3/config/0_6b_config.json"
if not run_command(f'curl -L -o 0.6B_config.json {config_url}'):
    print("Error: Failed to download config file!")
    sys.exit(1)

# Export to .pte file
print("\nExporting to ExecuTorch .pte format...")
export_cmd = (
    'python -m executorch.examples.models.llama.export_llama '
    '--model "qwen3_0_6b" '
    '--checkpoint pytorch_model_converted.bin '
    '--params 0.6B_config.json '
    '--output_name qwen3_finetuned.pte '
    '-kv --use_sdpa_with_kv_cache '
    '-X --xnnpack-extended-ops '
    '--max_context_length 1024 '
    '--max_seq_length 128 '
    '--dtype fp32 '
    '--metadata \'{"get_bos_id":199999, "get_eos_ids":[200020,199999]}\''
)
if not run_command(export_cmd):
    print("Error: Export to .pte failed!")
    sys.exit(1)

# Check output files
print("\nChecking output files...")
run_command("ls -lh qwen3_finetuned.pte")
run_command("ls -lh phone_model/tokenizer.json")

# Download files (Colab only)
if is_colab:
    try:
        from google.colab import files
        print("\nDownloading files for iOS deployment...")
        files.download("qwen3_finetuned.pte")
        files.download("phone_model/tokenizer.json")
        print("\n✅ Download complete!")
    except ImportError:
        print("\nNote: google.colab not available. Files are saved locally.")
else:
    print("\n✅ Files saved locally. You need these 2 files for iOS:")
    print("   1. qwen3_finetuned.pte (~470-500MB)")
    print("   2. phone_model/tokenizer.json")
    print("\nTransfer these files to your iOS device for deployment.")

