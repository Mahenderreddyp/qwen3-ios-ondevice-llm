# Dataset Notes

This project uses the **UltraChat 200K** dataset (HuggingFace: `HuggingFaceH4/ultrachat_200k`) for instruction-tuned fine-tuning.

## Details

- **Type:** Instruction-following / chat (multi-turn conversations)
- **Subset:** We typically use the first 10k–50k samples for fast iteration:
    - Example Colab: `train_sft[:50000]`
- **Format:** Each sample contains a message list (system, user, and assistant turns).  
  These are formatted with the Qwen3 chat template for compatibility.

## Why use UltraChat?

- **Rich Instruction Diversity:** Multiple domains, writing styles, and instructions.
- **Openly available** on HuggingFace Hub.
- **Well-structured** for multi-turn conversational fine-tuning.

## Sample entry

```json
{
  "id": "sample_00001",
  "conversation_id": "conv_1234",
  "messages": [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What's the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."}
  ]
}
```

In training, we convert each `messages` list into a single chat-formatted string to match the Qwen3 input expectations.

## Notes

- For better results, you can substitute or mix in Alpaca, ShareGPT, or other open instruction datasets.
- The full UltraChat 200K can be used for extended training, but smaller subsets are faster for experimentation.
- Always shuffle the dataset to avoid order effects.

See the training script (`training/ios_phone_finetune.py`) for exact loading and formatting logic.
