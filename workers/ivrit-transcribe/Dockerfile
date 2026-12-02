# RunPod serverless worker for Hebrew transcription with ivrit.ai models.
# Based on https://github.com/ivrit-ai/runpod-serverless (MIT), with the full
# ivrit-ai/whisper-large-v3-ct2 model baked in.
FROM pytorch/pytorch:2.7.1-cuda12.8-cudnn9-runtime

WORKDIR /

ENV LD_LIBRARY_PATH="/opt/conda/lib/python3.11/site-packages/nvidia/cudnn/lib:/opt/conda/lib/python3.11/site-packages/nvidia/cublas/lib"

RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg && rm -rf /var/lib/apt/lists/*

RUN pip3 install --no-cache-dir ivrit[all]==0.2.6 torch==2.7.1 torchaudio==2.7.1 torchvision==0.22.1 huggingface-hub==0.36.0 runpod

# Models are downloaded at build time so workers start without network access to Hugging Face.
RUN python3 -c 'import faster_whisper; faster_whisper.WhisperModel("ivrit-ai/whisper-large-v3-ct2", device="cpu")'
RUN python3 -c 'import faster_whisper; faster_whisper.WhisperModel("ivrit-ai/whisper-large-v3-turbo-ct2", device="cpu")'
RUN python3 -c 'import pyannote.audio; import torch; from pyannote.audio.core.task import Problem, Resolution, Specifications; torch.serialization.add_safe_globals([Problem, Resolution, Specifications, torch.torch_version.TorchVersion]); pyannote.audio.Pipeline.from_pretrained("ivrit-ai/pyannote-speaker-diarization-3.1")'
RUN python3 -c 'from speechbrain.inference.speaker import EncoderClassifier; EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb")'

ADD infer.py .

CMD [ "python", "-u", "/infer.py" ]
