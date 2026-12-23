#!/usr/bin/env python3
"""Install the optional offline helpers of the app into the project (.venv and .tools, both git-ignored)."""
import hashlib, io, os, platform, subprocess, sys, urllib.request, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.append(str(ROOT))
import audio
MODEL_URL='https://alphacephei.com/vosk/models/vosk-model-small-de-0.15.zip'; MODEL_MD5='4f21f92c0897b48287ef8839420608eb'  # published checksum
FILTER_URL='https://github.com/Rikorose/DeepFilterNet/releases/download/v0.5.6/deep-filter-0.5.6-'
FILES={('Windows','AMD64'):'x86_64-pc-windows-msvc.exe',('Darwin','arm64'):'aarch64-apple-darwin',('Darwin','x86_64'):'x86_64-apple-darwin',('Linux','x86_64'):'x86_64-unknown-linux-musl'}
WINDOWS_SHA256='75e11fa16445f560cb6b021521ddb89e89270d13b83089705d98776f58fd7915'  # of the file tested here, none is published

def fetch(url):
    print('Downloading',url,flush=True)
    with urllib.request.urlopen(url) as r: return r.read()

def main():
    python=next((p for p in (ROOT/'.venv/Scripts/python.exe',ROOT/'.venv/bin/python') if p.is_file()),sys.executable)
    subprocess.run([str(python),'-m','pip','install','-q','-r',str(Path(__file__).with_name('requirements.txt'))],check=True)
    if not audio.MODEL.is_dir():
        data=fetch(MODEL_URL)
        if hashlib.md5(data).hexdigest()!=MODEL_MD5: sys.exit('Speech model: wrong checksum')
        zipfile.ZipFile(io.BytesIO(data)).extractall(audio.MODEL.parent)
    if not audio.FILTER.is_file():
        name=FILES.get((platform.system(),platform.machine()))
        if not name: sys.exit(f'No noise filter for {platform.system()} {platform.machine()}')
        data=fetch(FILTER_URL+name)
        if name.endswith('.exe') and hashlib.sha256(data).hexdigest()!=WINDOWS_SHA256: sys.exit('Noise filter: wrong checksum')
        audio.FILTER.parent.mkdir(parents=True,exist_ok=True); audio.FILTER.write_bytes(data); os.chmod(audio.FILTER,0o755)
    print('Ready. Restart the app.')
if __name__=='__main__': main()
