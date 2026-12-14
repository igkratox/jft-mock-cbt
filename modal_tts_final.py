import os
import re
import json
import modal

app = modal.App("jft-tts-final")
model_vol = modal.Volume.from_name("jft-tts-models", create_if_missing=True)

tts_image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("ffmpeg", "libsndfile1", "git", "build-essential", "cmake")
    .pip_install("torch", "torchaudio", index_url="https://download.pytorch.org/whl/cpu")
    .pip_install(
        "onnxruntime", "huggingface_hub", "soundfile", "pydantic", "loguru",
        "transformers", "safetensors", "num2words", "cmudict", "cn2an",
        "g2p_en", "jieba", "pypinyin", "pyopenjtalk-plus", "scipy", "numpy", "numba",
        "edge-tts",
    )
    .run_commands(
        "pip install pyworld-prebuilt || pip install pyworld",
        "git clone --depth 1 https://github.com/litagin02/Style-Bert-VITS2.git /opt/Style-Bert-VITS2",
    )
)

# Winning hybrid combo:
# Men -> Batch 5 Style-Bert-VITS2 (natural, relaxed, style_weight=0.05, no pitch shift)
# Women -> Batch 3 Edge-TTS NanamiNeural (clear adult woman, subtle pitch diff)
ROLE_MAP = {
    "young_m": ("sbv2", "jvnv-M1-jp", 1.16),
    "manager_m": ("sbv2", "jvnv-M2-jp", 1.20),
    "staff_m": ("sbv2", "jvnv-M2-jp", 1.18),
    "announcer_m": ("sbv2", "jvnv-M2-jp", 1.20),
    "young_f": ("edge", "ja-JP-NanamiNeural", ("-10%", "+10Hz")),
    "calm_f": ("edge", "ja-JP-NanamiNeural", ("-12%", "-8Hz")),
    "staff_f": ("edge", "ja-JP-NanamiNeural", ("-12%", "-8Hz")),
    "announcer_f": ("edge", "ja-JP-NanamiNeural", ("-12%", "-4Hz")),
}


@app.cls(image=tts_image, cpu=2, memory=4096, max_containers=5, timeout=900, volumes={"/cache": model_vol})
class FinalTtsWorker:
    @modal.enter()
    def load_models(self):
        import sys
        from pathlib import Path
        from huggingface_hub import hf_hub_download, list_repo_files

        if "/opt/Style-Bert-VITS2" not in sys.path:
            sys.path.insert(0, "/opt/Style-Bert-VITS2")

        from style_bert_vits2.nlp import bert_models
        from style_bert_vits2.constants import Languages
        from style_bert_vits2.tts_model import TTSModel

        os.environ["HF_HOME"] = "/cache/hf"
        bert_models.load_model(Languages.JP, "ku-nlp/deberta-v2-large-japanese-char-wwm")
        bert_models.load_tokenizer(Languages.JP, "ku-nlp/deberta-v2-large-japanese-char-wwm")
        for _bm in getattr(bert_models, "__loaded_models", {}).values():
            _bm.float()

        repo_files = list_repo_files("litagin/style_bert_vits2_jvnv")
        jvnv_root = Path("/cache/jvnv")
        self.models = {}
        for spk in ("jvnv-M1-jp", "jvnv-M2-jp"):
            st = [f for f in repo_files if f.startswith(f"{spk}/") and f.endswith(".safetensors")][0]
            for fn in (st, f"{spk}/config.json", f"{spk}/style_vectors.npy"):
                if not (jvnv_root / fn).exists():
                    hf_hub_download(repo_id="litagin/style_bert_vits2_jvnv", filename=fn, local_dir=jvnv_root)
            self.models[spk] = TTSModel(
                model_path=jvnv_root / st,
                config_path=jvnv_root / f"{spk}/config.json",
                style_vec_path=jvnv_root / f"{spk}/style_vectors.npy",
                device="cpu",
            )
        model_vol.commit()

    def _make_sfx_intro(self, sfx_type: str, tmp_dir: str):
        import subprocess
        from pathlib import Path

        tmp = Path(tmp_dir)
        out = tmp / "sfx_intro.wav"
        if sfx_type == "konbini":
            subprocess.run(["ffmpeg","-y","-f","lavfi","-i","sine=frequency=784:duration=0.18","-f","lavfi","-i","sine=frequency=659:duration=0.32","-filter_complex","[0:a]volume=0.09[a];[1:a]volume=0.09,afade=t=out:st=0.15:d=0.17[b];[a][b]concat=n=2:v=0:a=1","-ar","44100","-ac","1",str(out)], capture_output=True)
            return str(out)
        if sfx_type == "station":
            subprocess.run(["ffmpeg","-y","-f","lavfi","-i","sine=frequency=523:duration=0.18","-f","lavfi","-i","sine=frequency=659:duration=0.18","-f","lavfi","-i","sine=frequency=784:duration=0.36","-filter_complex","[0:a]volume=0.08[a];[1:a]volume=0.08[b];[2:a]volume=0.08,afade=t=out:st=0.15:d=0.21[c];[a][b][c]concat=n=3:v=0:a=1","-ar","44100","-ac","1",str(out)], capture_output=True)
            return str(out)
        if sfx_type == "phone":
            subprocess.run(["ffmpeg","-y","-f","lavfi","-i","sine=frequency=400:duration=0.45","-f","lavfi","-i","anullsrc=r=44100:cl=mono:d=0.35","-f","lavfi","-i","sine=frequency=400:duration=0.35","-filter_complex","[0:a]tremolo=f=16:d=0.6,volume=0.08[r1];[2:a]tremolo=f=16:d=0.6,volume=0.08[r2];[r1][1:a][r2]concat=n=3:v=0:a=1","-ar","44100","-ac","1",str(out)], capture_output=True)
            return str(out)
        if sfx_type == "cafe":
            subprocess.run(["ffmpeg","-y","-f","lavfi","-i","sine=frequency=2450:duration=0.08","-filter_complex","[0:a]volume=0.05,afade=t=out:st=0.01:d=0.07","-ar","44100","-ac","1",str(out)], capture_output=True)
            return str(out)
        if sfx_type == "car":
            subprocess.run(["ffmpeg","-y","-f","lavfi","-i","anoisesrc=color=brown:d=1.5:amplitude=0.05","-filter_complex","[0:a]lowpass=f=220,afade=t=in:st=0:d=0.25,afade=t=out:st=0.9:d=0.6","-ar","44100","-ac","1",str(out)], capture_output=True)
            return str(out)
        return None

    @modal.method()
    def render_clip(self, clip: dict):
        import asyncio, subprocess, tempfile, shutil
        from pathlib import Path
        import soundfile as sf
        import edge_tts

        tmp = Path(tempfile.mkdtemp())
        try:
            sil_lead, sil_turn, sil_think, sil_tail = tmp / "l.wav", tmp / "t.wav", tmp / "th.wav", tmp / "ta.wav"
            for p, d in [(sil_lead, "0.55"), (sil_turn, "0.85"), (sil_think, "1.20"), (sil_tail, "0.85")]:
                subprocess.run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", d, str(p)], capture_output=True)

            parts = [str(sil_lead)]
            sfx_type = clip.get("sfx", "none")
            intro_sfx = self._make_sfx_intro(sfx_type, str(tmp))
            if intro_sfx:
                parts.extend([intro_sfx, str(sil_turn)])

            turns = clip["turns"]
            for idx, turn in enumerate(turns):
                eng, voice, param = ROLE_MAP.get(turn["role"], ("edge", "ja-JP-NanamiNeural", ("-10%", "+0Hz")))
                raw_txt = re.sub(r"\[[a-zA-Z_]+\]\s*", "", turn["text"]).strip()
                norm_w = tmp / f"t{idx}.wav"
                af = "highpass=f=300,lowpass=f=3400" if turn.get("phone") else "anull"

                if eng == "sbv2":
                    txt = raw_txt.replace("！", "。").replace("？", "?").replace("〜", "ー").replace("…", "、")
                    txt = re.sub(r"[「」『』（）()\[\]・\s]", "", txt) or "はい。"
                    sr, wav = self.models[voice].infer(text=txt, style="Neutral", style_weight=0.05, sdp_ratio=0.10, length=param)
                    raw_w = tmp / f"t{idx}_raw.wav"
                    sf.write(raw_w, wav, sr)
                    subprocess.run(["ffmpeg", "-y", "-i", str(raw_w), "-af", af, "-ar", "44100", "-ac", "1", str(norm_w)], capture_output=True)
                else:
                    rate, pitch = param
                    raw_mp3 = tmp / f"t{idx}_raw.mp3"
                    asyncio.run(edge_tts.Communicate(raw_txt, voice, rate=rate, pitch=pitch).save(str(raw_mp3)))
                    subprocess.run(["ffmpeg", "-y", "-i", str(raw_mp3), "-af", af, "-ar", "44100", "-ac", "1", str(norm_w)], capture_output=True)

                parts.append(str(norm_w))
                if idx < len(turns) - 1:
                    parts.append(str(sil_think if turn.get("pause") == "think" else sil_turn))
            parts.append(str(sil_tail))

            lt = tmp / "list.txt"
            lt.write_text("\n".join(f"file '{p}'" for p in parts))
            vw = tmp / "voice.wav"
            subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lt), str(vw)], capture_output=True)

            out_mp3 = tmp / f"{clip['id']}.mp3"
            amb_amp = "0.005" if sfx_type in ("station", "cafe") else "0.0012"
            subprocess.run([
                "ffmpeg", "-y", "-i", str(vw),
                "-f", "lavfi", "-i", f"anoisesrc=color=pink:amplitude={amb_amp}",
                "-filter_complex", "[0:a]loudnorm=I=-16:TP=-1.5:LRA=11[v];[1:a]lowpass=f=800[n];[v][n]amix=inputs=2:duration=first:dropout_transition=0",
                "-c:a", "libmp3lame", "-b:a", "96k", str(out_mp3),
            ], capture_output=True)
            return (clip["id"], out_mp3.read_bytes())
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


@app.local_entrypoint()
def main(clips_json: str, out_dir: str):
    import time

    with open(clips_json, encoding="utf-8") as f:
        all_clips = json.load(f)
    os.makedirs(out_dir, exist_ok=True)
    clips = [
        c for c in all_clips
        if not (os.path.exists(os.path.join(out_dir, f"{c['id']}.mp3"))
                and os.path.getsize(os.path.join(out_dir, f"{c['id']}.mp3")) > 15000)
    ]
    total_all = len(all_clips)
    already = total_all - len(clips)
    total = len(clips)
    if total == 0:
        print(f"All {total_all} clips already exist (>15KB) in {out_dir}!", flush=True)
        return
    worker = FinalTtsWorker()
    t0 = time.time()
    print(f"Total: {total_all} | Already done: {already} | Rendering: {total} clips in batches of 50...", flush=True)
    done_now = 0
    chunk_size = 50
    for start in range(0, total, chunk_size):
        batch = clips[start:start + chunk_size]
        for attempt in range(2):
            try:
                for cid, data in worker.render_clip.map(batch, order_outputs=False):
                    p = os.path.join(out_dir, f"{cid}.mp3")
                    with open(p, "wb") as f:
                        f.write(data)
                    done_now += 1
                    if done_now <= 5 or done_now % 15 == 0 or done_now == total:
                        elapsed = time.time() - t0
                        eta = ((total - done_now) / (done_now / elapsed)) if done_now > 0 else 0
                        done_tot = already + done_now
                        pct = (done_tot / total_all) * 100
                        print(f"[{done_tot}/{total_all}] {pct:5.1f}% | {cid}.mp3 ({len(data)//1024} KB) | {elapsed:.0f}s elapsed | ETA: ~{eta/60:.1f}m", flush=True)
                break
            except Exception as exc:
                print(f"Batch {start} attempt {attempt+1} error: {exc} — retrying remaining...", flush=True)
                batch = [
                    c for c in batch
                    if not (os.path.exists(os.path.join(out_dir, f"{c['id']}.mp3"))
                            and os.path.getsize(os.path.join(out_dir, f"{c['id']}.mp3")) > 15000)
                ]
    print(f"Done! {done_now} new clips saved to {out_dir} in {(time.time()-t0)/60:.1f}m.", flush=True)
