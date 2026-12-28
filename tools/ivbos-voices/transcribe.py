import sys, os, torch, librosa
from transformers import pipeline
asr = pipeline('automatic-speech-recognition', model='openai/whisper-large-v3-turbo', torch_dtype=torch.float16, device='cuda:0')
d = sys.argv[1]
with open(os.path.join(d, 'TRANSCRIPTS.txt'), 'w', encoding='utf-8') as f:
    for n in sorted(os.listdir(d)):
        if n.endswith('.wav'):
            y, _ = librosa.load(os.path.join(d, n), sr=16000); t = asr({'raw': y, 'sampling_rate': 16000}, generate_kwargs={'language': 'english'})['text'].strip()
            f.write(n + '\t' + t + '\n'); print(n, '|', t, flush=True)
