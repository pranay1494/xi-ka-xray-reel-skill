#!/bin/bash
# setup.sh <work_dir>   one-time setup: Maya 2 voice (5 GB), Whisper checker, word aligner, photo cut-out model, two Python environments. Safe to re-run.
# Needs uv, about 17 GB free disk and 15 GB RAM. Hosts: huggingface.co and its download hosts, github.com, pypi.org.
set -e; mkdir -p "$1"; cd "$1"; H=https://huggingface.co; M=$H/maya-research/maya2-native/resolve/main
get(){ [ -s "$2" ] || { curl -fsSL --retry 4 -C - -o "$2.part" "$1" && mv "$2.part" "$2"; }; }
mkdir -p maya/backbone mimi asr
[ -d maya_src ] || git clone -q --depth 1 https://github.com/MayaResearch/maya2-native maya_src
(for f in backbone/config.json backbone/generation_config.json backbone/tokenizer.json backbone/tokenizer_config.json config.json maya3_config.json model.safetensors.index.json model-00002-of-00002.safetensors; do get $M/$f maya/$f; done) & a=$!
get $M/model-00001-of-00002.safetensors maya/model-00001-of-00002.safetensors & b=$!
(for f in config.json preprocessor_config.json model.safetensors; do get $H/kyutai/mimi/resolve/main/$f mimi/$f; done) & c=$!
([ -s asr/sherpa-onnx-whisper-turbo/turbo-tokens.txt ] || curl -fsSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-turbo.tar.bz2 | tar xj -C asr) & d=$!
(uv venv -q --allow-existing --python 3.11 voice-env && uv pip install -q --python voice-env/bin/python torch==2.8.0 transformers==5.6.2 'tokenizers>=0.22,<0.23' numpy scipy soundfile safetensors pyyaml) & e=$!
(uv venv -q --allow-existing check-env && uv pip install -q --python check-env/bin/python sherpa-onnx numpy soundfile scipy onnxruntime pillow pymatting) & g=$!
(mkdir -p ctc cut; W=$H/Harveenchadha/vakyansh-wav2vec2-hindi-him-4200/resolve/main; for f in config.json preprocessor_config.json special_tokens_map.json tokenizer_config.json vocab.json pytorch_model.bin; do get $W/$f ctc/$f; done
 get https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-portrait-epoch_150.onnx cut/birefnet.onnx) & i=$!
for p in $a $b $c $d $e $g $i; do wait $p; done; echo "voice setup ready in $PWD"
