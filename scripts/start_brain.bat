@echo off
cd /d C:\llama\llama-b11716-bin-win-cuda-12.4-x64
llama-server.exe -hf unsloth/Qwen3.6-35B-A3B-GGUF:UD-Q4_K_M -ngl 99 --n-cpu-moe 24 -c 16384 --flash-attn on --port 8080 --no-mmproj --load-mode none