from huggingface_hub import snapshot_download
p = snapshot_download('Qwen/Qwen2.5-0.5B-Instruct', allow_patterns=['*.json', '*.txt', 'model.safetensors'])
print('DONE', p)
