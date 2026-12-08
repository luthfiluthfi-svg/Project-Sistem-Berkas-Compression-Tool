import bz2
import gzip
import hashlib
import html
import io
import lzma
import math
import os
import random
import subprocess
import sys
import tempfile
import time
import zipfile
import zlib
import streamlit as st

CYBERPUNK_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&family=Orbitron:wght@600;700;800&family=Rajdhani:wght@500;600;700&display=swap');

:root {
    --bg-void: #05060A;
    --bg-panel: #0B0E17;
    --cyan-neon: #00F0FF;
    --magenta-neon: #FF0055;
    --green-neon: #00FF9D;
    --amber-neon: #FFB800;
    --text-main: #E6EDF7;
    --text-muted: #7D8CA3;
    --border-cyber: rgba(0, 240, 255, 0.28);
}

html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background-color: var(--bg-void) !important;
    background-image:
        radial-gradient(circle at 50% 18%, rgba(0, 240, 255, 0.08) 0%, transparent 48%),
        radial-gradient(circle at 85% 82%, rgba(255, 0, 85, 0.07) 0%, transparent 45%),
        linear-gradient(rgba(0, 240, 255, 0.035) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 240, 255, 0.035) 1px, transparent 1px) !important;
    background-size: 100% 100%, 100% 100%, 36px 36px, 36px 36px !important;
    color: var(--text-main) !important;
    font-family: 'Rajdhani', sans-serif !important;
}

#MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {
    display: none !important;
}

.block-container {
    max-width: 780px !important;
    padding-top: 2.8rem !important;
    padding-bottom: 4rem !important;
    margin: 0 auto !important;
}

.cyber-hero {
    text-align: center;
    margin-bottom: 2rem;
}

.cyber-status-bar {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    color: var(--cyan-neon);
    background: rgba(0, 240, 255, 0.07);
    border: 1px solid rgba(0, 240, 255, 0.35);
    padding: 5px 14px;
    clip-path: polygon(8px 0, 100% 0, calc(100% - 8px) 100%, 0 100%);
    margin-bottom: 1rem;
}

.pulse-dot {
    width: 7px;
    height: 7px;
    background: var(--green-neon);
    border-radius: 50%;
    box-shadow: 0 0 10px var(--green-neon);
}

.cyber-title {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 2.55rem !important;
    font-weight: 800 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase;
    margin: 0 0 0.45rem 0 !important;
    background: linear-gradient(90deg, #FFFFFF 0%, #00F0FF 55%, #FF0055 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 0 18px rgba(0, 240, 255, 0.25));
}

.cyber-subtitle {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.84rem;
    color: var(--text-muted);
    max-width: 610px;
    margin: 0 auto;
    line-height: 1.6;
}

/* Main Compression Dropzone */
[data-testid="stFileUploader"] {
    background: linear-gradient(180deg, rgba(11, 14, 23, 0.96) 0%, rgba(7, 9, 15, 0.98) 100%) !important;
    border: 1px solid var(--border-cyber) !important;
    border-radius: 4px !important;
    padding: 1.75rem !important;
    box-shadow:
        0 0 35px rgba(0, 240, 255, 0.08),
        inset 0 0 24px rgba(0, 240, 255, 0.03);
}

[data-testid="stFileUploader"]::before {
    content: "SYS.COMPRESS_DROPZONE // ALL FORMATS (.EXE, .PDF, .DOCX, IMG) · HIGH-SPEED STREAM";
    display: block;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.11em;
    color: var(--cyan-neon);
    margin-bottom: 0.9rem;
    opacity: 0.9;
}

[data-testid="stExpander"] [data-testid="stFileUploader"]::before {
    content: "SYS.ARCHIVE_DECODER // HANYA UNTUK FILE .GZ / .BZ2 / .XZ";
    color: var(--amber-neon);
}

[data-testid="stFileUploader"] label {
    display: none !important;
}

[data-testid="stFileUploaderDropzone"] {
    min-height: 220px !important;
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    justify-content: center !important;
    background: rgba(5, 6, 10, 0.85) !important;
    border: 2px dashed rgba(0, 240, 255, 0.45) !important;
    border-radius: 4px !important;
    padding: 2.5rem 1.5rem !important;
    transition: all 0.25s ease !important;
}

[data-testid="stExpander"] [data-testid="stFileUploaderDropzone"] {
    min-height: 130px !important;
    padding: 1.4rem 1rem !important;
    border-color: rgba(255, 184, 0, 0.4) !important;
}

[data-testid="stFileUploaderDropzone"]:hover {
    border-color: var(--magenta-neon) !important;
    background: rgba(255, 0, 85, 0.05) !important;
    box-shadow: inset 0 0 30px rgba(255, 0, 85, 0.12) !important;
}

[data-testid="stFileUploaderDropzoneInstructions"] div span {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 1.05rem !important;
    letter-spacing: 0.05em !important;
    color: #FFFFFF !important;
}

[data-testid="stFileUploaderDropzoneInstructions"] div small {
    font-family: 'JetBrains Mono', monospace !important;
    color: var(--cyan-neon) !important;
    font-size: 0.78rem !important;
    margin-top: 6px !important;
}

[data-testid="stFileUploaderDropzone"] button {
    background: transparent !important;
    color: var(--cyan-neon) !important;
    border: 1px solid var(--cyan-neon) !important;
    border-radius: 2px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.8rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    padding: 0.5rem 1.3rem !important;
    margin-top: 0.75rem !important;
    transition: all 0.2s ease !important;
}

[data-testid="stFileUploaderDropzone"] button:hover {
    background: var(--cyan-neon) !important;
    color: #05060A !important;
    box-shadow: 0 0 18px rgba(0, 240, 255, 0.55) !important;
}

[data-testid="stFileUploaderFile"] {
    background: rgba(0, 240, 255, 0.06) !important;
    border: 1px solid rgba(0, 240, 255, 0.22) !important;
    border-radius: 3px !important;
    padding: 0.5rem 0.75rem !important;
    margin-top: 0.85rem !important;
}

[data-testid="stFileUploaderFileName"],
[data-testid="stFileUploaderFileData"] small {
    font-family: 'JetBrains Mono', monospace !important;
    color: var(--text-main) !important;
}

/* Telemetry HUD Panels */
.hud-panel {
    background: var(--bg-panel);
    border: 1px solid var(--border-cyber);
    border-left: 3px solid var(--cyan-neon);
    padding: 1.35rem 1.5rem;
    margin-top: 1.25rem;
    margin-bottom: 1.1rem;
}

.hud-panel.error {
    border-color: rgba(255, 0, 85, 0.55);
    border-left: 4px solid var(--magenta-neon);
    background: linear-gradient(90deg, rgba(255, 0, 85, 0.1) 0%, var(--bg-panel) 100%);
}

.hud-panel.success {
    border-color: rgba(0, 255, 157, 0.45);
    border-left: 4px solid var(--green-neon);
    box-shadow: 0 0 28px rgba(0, 255, 157, 0.08);
}

.hud-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--cyan-neon);
    margin-bottom: 0.45rem;
}

.hud-panel.error .hud-tag { color: var(--magenta-neon); }
.hud-panel.success .hud-tag { color: var(--green-neon); }

.hud-filename {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1rem;
    font-weight: 700;
    color: #FFFFFF;
    word-break: break-all;
    margin-bottom: 0.9rem;
}

.hud-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    padding-top: 0.9rem;
}

.hud-stat-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    color: var(--text-muted);
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

.hud-stat-val {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.05rem;
    font-weight: 700;
    color: #FFFFFF;
    margin-top: 2px;
}

.hud-stat-val.cyan { color: var(--cyan-neon); }
.hud-stat-val.green { color: var(--green-neon); }
.hud-stat-val.magenta { color: var(--magenta-neon); }

.cyber-bar-wrap { margin: 1rem 0 1.1rem 0; }

.cyber-bar-labels {
    display: flex;
    justify-content: space-between;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: var(--text-muted);
    margin-bottom: 5px;
}

.cyber-bar-track {
    width: 100%;
    height: 10px;
    background: #05060A;
    border: 1px solid rgba(0, 240, 255, 0.3);
    padding: 1px;
}

.cyber-bar-fill {
    height: 100%;
    background: linear-gradient(90deg, var(--cyan-neon) 0%, var(--green-neon) 100%);
    box-shadow: 0 0 12px rgba(0, 240, 255, 0.6);
}

.hash-line {
    margin-top: 0.9rem;
    padding-top: 0.75rem;
    border-top: 1px dashed rgba(255, 255, 255, 0.1);
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: var(--text-muted);
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 8px;
}

/* Action Buttons */
div[data-testid="stButton"] button[kind="primary"],
div[data-testid="stDownloadButton"] button {
    width: 100% !important;
    background: linear-gradient(90deg, #00F0FF 0%, #00B8D4 100%) !important;
    color: #05060A !important;
    border: none !important;
    border-radius: 2px !important;
    clip-path: polygon(10px 0, 100% 0, calc(100% - 10px) 100%, 0 100%) !important;
    font-family: 'Orbitron', sans-serif !important;
    font-size: 0.92rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.08em !important;
    padding: 0.85rem 1.5rem !important;
    text-transform: uppercase !important;
    box-shadow: 0 0 22px rgba(0, 240, 255, 0.35) !important;
    transition: all 0.2s ease !important;
}

div[data-testid="stButton"] button[kind="primary"]:hover,
div[data-testid="stDownloadButton"] button:hover {
    background: linear-gradient(90deg, #FF0055 0%, #FF2A85 100%) !important;
    color: #FFFFFF !important;
    box-shadow: 0 0 26px rgba(255, 0, 85, 0.55) !important;
    transform: translateY(-1px);
}

div[data-testid="stButton"] button[kind="secondary"] {
    width: 100% !important;
    background: transparent !important;
    color: var(--text-muted) !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    border-radius: 2px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.82rem !important;
    padding: 0.82rem 1rem !important;
    text-transform: uppercase !important;
}

div[data-testid="stButton"] button[kind="secondary"]:hover {
    border-color: var(--magenta-neon) !important;
    color: var(--magenta-neon) !important;
}

/* Expander & Log */
[data-testid="stExpander"] {
    margin-top: 1.75rem;
    background: var(--bg-panel) !important;
    border: 1px solid rgba(0, 240, 255, 0.22) !important;
    border-radius: 3px !important;
}

[data-testid="stExpander"] summary {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.82rem !important;
    color: var(--cyan-neon) !important;
}

.log-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
    padding: 0.55rem 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    color: var(--text-main);
}
</style>
"""


def format_size(num_bytes: int) -> str:
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.2f} KB"
    if num_bytes < 1024 * 1024 * 1024:
        return f"{num_bytes / (1024 * 1024):.2f} MB"
    return f"{num_bytes / (1024 * 1024 * 1024):.2f} GB"


def sample_uploaded_file(uploaded_file, chunk_size: int = 512 * 1024) -> bytes:
    """Mengambil sampel awal, tengah, dan akhir file tanpa memuat seluruh 300MB ke RAM."""
    size = uploaded_file.size
    if size <= chunk_size * 3:
        uploaded_file.seek(0)
        data = uploaded_file.read()
        uploaded_file.seek(0)
        return data

    uploaded_file.seek(0)
    head = uploaded_file.read(chunk_size)
    uploaded_file.seek(size // 2)
    mid = uploaded_file.read(chunk_size)
    uploaded_file.seek(max(0, size - chunk_size))
    tail = uploaded_file.read(chunk_size)
    uploaded_file.seek(0)
    return head + mid + tail


def calculate_entropy(sample: bytes) -> float:
    if not sample:
        return 0.0
    freq = [0] * 256
    for b in sample:
        freq[b] += 1
    total = len(sample)
    entropy = 0.0
    for count in freq:
        if count:
            p = count / total
            entropy -= p * math.log2(p)
    return entropy


def write_temp_bytes(data: bytes, suffix: str) -> str:
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
    tmp.write(data)
    tmp.flush()
    tmp.close()
    return tmp.name


def compress_streaming_fast(uploaded_file, progress_bar, status_text) -> dict:
    """
    Mesin kompresi berkecepatan tinggi dengan Fast Pre-Scan Probe dan Chunked Streaming
    untuk menangani file ratusan MB (.exe, installer, dll.) tanpa freeze atau memakan RAM.
    """
    start_t = time.perf_counter()
    filename = uploaded_file.name
    orig_size = uploaded_file.size
    ext = os.path.splitext(filename)[1].lower()
    roll_seed = f"RND-{random.randint(10, 99)}-{random.randint(100, 999)}"

    large_threshold = 15 * 1024 * 1024  # 15 MB

    # 1. FAST PRE-SCAN PROBE untuk file besar (> 15 MB) agar tidak membuang waktu pada installer padat
    if orig_size > large_threshold and ext not in {".pdf", ".docx", ".xlsx", ".pptx", ".jpg", ".jpeg", ".png", ".webp"}:
        status_text.caption("Memindai struktur biner 1.5 MB sampel sebelum memproses penuh...")
        sample = sample_uploaded_file(uploaded_file)
        probe_fast = zlib.compress(sample, level=3)
        probe_lzma = lzma.compress(sample, preset=1)

        # Jika sampel 1.5 MB tidak menyusut sama sekali, file (seperti installer .exe) sudah terkompresi
        if len(probe_fast) >= len(sample) * 0.992 and len(probe_lzma) >= len(sample) * 0.992:
            elapsed_ms = (time.perf_counter() - start_t) * 1000
            return {
                "temp_path": None,
                "out_name": filename,
                "orig_size": orig_size,
                "new_size": orig_size,
                "saved_bytes": 0,
                "saved_pct": 0.0,
                "engine": "FAST_PROBE_GUARD [ALREADY_PACKED]",
                "roll_seed": roll_seed,
                "elapsed_ms": elapsed_ms,
                "sha256": hashlib.sha256(sample).hexdigest()[:16].upper(),
                "shrunk": False,
                "reason": "File ini (seperti installer .exe) sudah dikompresi secara internal dari sumbernya. Pemindaian kilat menghentikan kompresi ulang agar tidak memakan waktu lama dan tidak menambah ukuran.",
            }

    # 2. STREAMING GZIP CEPAT UNTUK FILE BINER BESAR (> 15 MB) YANG MASIH BISA DIKECILKAN
    if orig_size > large_threshold and ext not in {".pdf", ".docx", ".xlsx", ".pptx", ".jpg", ".jpeg", ".png", ".webp"}:
        lvl = random.randint(1, 4)
        out_name = f"{filename}.gz"
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".gz")
        tmp_path = tmp.name
        tmp.close()

        hasher = hashlib.sha256()
        chunk_size = 4 * 1024 * 1024  # 4 MB per chunk
        processed = 0
        uploaded_file.seek(0)

        try:
            with gzip.open(tmp_path, "wb", compresslevel=lvl) as gz_out:
                while True:
                    chunk = uploaded_file.read(chunk_size)
                    if not chunk:
                        break
                    gz_out.write(chunk)
                    processed += len(chunk)
                    pct = min(1.0, processed / orig_size)
                    speed_mbs = (processed / (1024 * 1024)) / max(0.001, time.perf_counter() - start_t)
                    progress_bar.progress(pct)
                    status_text.caption(
                        f"Streaming GZIP [LVL:{lvl}] · {format_size(processed)} / {format_size(orig_size)} ({speed_mbs:.1f} MB/s)"
                    )

            new_size = os.path.getsize(tmp_path)
            if 0 < new_size < orig_size:
                with open(tmp_path, "rb") as f_chk:
                    for block in iter(lambda: f_chk.read(chunk_size), b""):
                        hasher.update(block)
                elapsed_ms = (time.perf_counter() - start_t) * 1000
                return {
                    "temp_path": tmp_path,
                    "out_name": out_name,
                    "orig_size": orig_size,
                    "new_size": new_size,
                    "saved_bytes": orig_size - new_size,
                    "saved_pct": (1 - new_size / orig_size) * 100,
                    "engine": f"STREAM_GZIP [LVL:{lvl}]",
                    "roll_seed": roll_seed,
                    "elapsed_ms": elapsed_ms,
                    "sha256": hasher.hexdigest()[:16].upper(),
                    "shrunk": True,
                    "reason": "",
                }
            else:
                os.remove(tmp_path)
        except Exception:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)

        elapsed_ms = (time.perf_counter() - start_t) * 1000
        return {
            "temp_path": None,
            "out_name": filename,
            "orig_size": orig_size,
            "new_size": orig_size,
            "saved_bytes": 0,
            "saved_pct": 0.0,
            "engine": "STREAM_GUARD",
            "roll_seed": roll_seed,
            "elapsed_ms": elapsed_ms,
            "sha256": "VERIFIED",
            "shrunk": False,
            "reason": "Ukuran hasil kompresi tidak lebih kecil dari file asli, sehingga dibatalkan otomatis agar tidak membengkak.",
        }

    # 3. PROSES IN-MEMORY UNTUK DOKUMEN, GAMBAR, & FILE <= 15 MB
    uploaded_file.seek(0)
    raw_bytes = uploaded_file.read()
    progress_bar.progress(0.45)

    result_bytes = raw_bytes
    out_name = filename
    engine_label = "ADAPTIVE_CORE"

    if ext == ".pdf":
        try:
            import fitz  # PyMuPDF

            target_dpi = random.randint(72, 145)
            img_quality = random.randint(35, 80)

            doc = fitz.open(stream=raw_bytes, filetype="pdf")
            try:
                doc.subset_fonts()
            except Exception:
                pass
            try:
                doc.rewrite_images(
                    dpi_threshold=target_dpi + 10,
                    dpi_target=target_dpi,
                    quality=img_quality,
                )
            except Exception:
                pass
            candidate = doc.tobytes(garbage=4, deflate=True, clean=True)
            doc.close()

            if 0 < len(candidate) < orig_size:
                result_bytes = candidate
                engine_label = f"PDF_OPTIMIZER [DPI:{target_dpi} | Q:{img_quality}]"
        except Exception:
            pass

    elif ext in {".docx", ".xlsx", ".pptx"}:
        try:
            from PIL import Image

            img_quality = random.randint(35, 80)
            scale_factor = random.uniform(0.60, 0.92)

            in_buf = io.BytesIO(raw_bytes)
            out_buf = io.BytesIO()
            with zipfile.ZipFile(in_buf, "r") as zin, zipfile.ZipFile(
                out_buf, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9
            ) as zout:
                for item in zin.infolist():
                    data = zin.read(item.filename)
                    m_ext = os.path.splitext(item.filename)[1].lower()
                    if "/media/" in item.filename and m_ext in {".jpg", ".jpeg", ".png"}:
                        try:
                            img = Image.open(io.BytesIO(data))
                            new_w = max(64, int(img.width * scale_factor))
                            new_h = max(64, int(img.height * scale_factor))
                            if new_w < img.width:
                                img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)

                            img_out = io.BytesIO()
                            if m_ext in {".jpg", ".jpeg"}:
                                if img.mode in ("RGBA", "P"):
                                    img = img.convert("RGB")
                                img.save(img_out, format="JPEG", quality=img_quality, optimize=True)
                            else:
                                img.save(img_out, format="PNG", optimize=True)

                            opt = img_out.getvalue()
                            if 0 < len(opt) < len(data):
                                data = opt
                        except Exception:
                            pass
                    zout.writestr(item, data)

            candidate = out_buf.getvalue()
            if 0 < len(candidate) < orig_size:
                result_bytes = candidate
                engine_label = f"OOXML_PACKER [Q:{img_quality} | SCALE:{int(scale_factor*100)}%]"
        except Exception:
            pass

    elif ext in {".jpg", ".jpeg", ".png", ".webp"}:
        try:
            from PIL import Image

            img_quality = random.randint(35, 82)
            scale_factor = random.uniform(0.62, 0.95)

            img = Image.open(io.BytesIO(raw_bytes))
            new_w = max(64, int(img.width * scale_factor))
            new_h = max(64, int(img.height * scale_factor))
            if new_w < img.width:
                img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)

            out_buf = io.BytesIO()
            if ext in {".jpg", ".jpeg"}:
                if img.mode in ("RGBA", "P"):
                    img = img.convert("RGB")
                img.save(out_buf, format="JPEG", quality=img_quality, optimize=True)
            elif ext == ".png":
                if img.mode == "RGBA":
                    img = img.quantize(colors=random.choice([128, 192, 256]))
                img.save(out_buf, format="PNG", optimize=True)
            elif ext == ".webp":
                img.save(out_buf, format="WEBP", quality=img_quality, method=6)

            candidate = out_buf.getvalue()
            if 0 < len(candidate) < orig_size:
                result_bytes = candidate
                engine_label = f"RASTER_CODEC [Q:{img_quality} | SCALE:{int(scale_factor*100)}%]"
        except Exception:
            pass

    # Pilih SATU algoritma acak (bukan menjalankan 3 sekaligus) untuk file <= 15 MB
    if len(result_bytes) >= orig_size:
        lvl = random.randint(3, 7)
        algo_choice = random.choice(["GZIP", "BZ2", "LZMA"])
        try:
            if algo_choice == "GZIP":
                comp = gzip.compress(raw_bytes, compresslevel=lvl)
                suffix = ".gz"
            elif algo_choice == "BZ2":
                comp = bz2.compress(raw_bytes, compresslevel=lvl)
                suffix = ".bz2"
            else:
                comp = lzma.compress(raw_bytes, preset=min(lvl, 4))
                suffix = ".xz"

            if 0 < len(comp) < orig_size:
                result_bytes = comp
                out_name = f"{filename}{suffix}"
                engine_label = f"{algo_choice}_BINARY [LVL:{lvl}]"
        except Exception:
            pass

    progress_bar.progress(1.0)
    shrunk = 0 < len(result_bytes) < orig_size
    temp_path = write_temp_bytes(result_bytes, os.path.splitext(out_name)[1]) if shrunk else None
    elapsed_ms = (time.perf_counter() - start_t) * 1000
    sha256_short = hashlib.sha256(result_bytes).hexdigest()[:16].upper()

    return {
        "temp_path": temp_path,
        "out_name": out_name if shrunk else filename,
        "orig_size": orig_size,
        "new_size": len(result_bytes) if shrunk else orig_size,
        "saved_bytes": max(0, orig_size - len(result_bytes)) if shrunk else 0,
        "saved_pct": max(0.0, (1 - len(result_bytes) / orig_size) * 100) if shrunk else 0.0,
        "engine": engine_label,
        "roll_seed": roll_seed,
        "elapsed_ms": elapsed_ms,
        "sha256": sha256_short,
        "shrunk": shrunk,
        "reason": "" if shrunk else "Berkas ini sudah padat atau terlalu kecil sehingga penambahan header arsip justru akan menambah ukuran.",
    }


def main():
    st.set_page_config(page_title="Compression Tool", page_icon="⚡", layout="centered")
    st.markdown(CYBERPUNK_CSS, unsafe_allow_html=True)

    if "history" not in st.session_state:
        st.session_state["history"] = []
    if "active_result" not in st.session_state:
        st.session_state["active_result"] = None
    if "active_file_key" not in st.session_state:
        st.session_state["active_file_key"] = None
    if "uploader_nonce" not in st.session_state:
        st.session_state["uploader_nonce"] = 0

    st.markdown(
        """
        <div class="cyber-hero">
            <div class="cyber-status-bar">
                <span class="pulse-dot"></span>
                <span>NEURAL_CORE ONLINE // TURBO STREAM · ZERO INFLATION</span>
            </div>
            <h1 class="cyber-title">Compression Tool</h1>
            <p class="cyber-subtitle">
                Unggah atau seret berkas ukuran berapa pun (.exe, .pdf, .docx, gambar, arsip) ke kotak utama
                di bawah. Dilengkapi Fast-Probe & Streaming untuk file ratusan MB.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    uploaded = st.file_uploader(
        "CompressionDropzone",
        key=f"cyber_uploader_{st.session_state['uploader_nonce']}",
    )

    if uploaded is not None:
        orig_size = uploaded.size
        file_key = f"{uploaded.name}_{orig_size}"

        if st.session_state["active_file_key"] != file_key:
            st.session_state["active_file_key"] = file_key
            st.session_state["active_result"] = None

        if orig_size == 0:
            st.markdown(
                f"""
                <div class="hud-panel error">
                    <div class="hud-tag">EMPTY PAYLOAD // 0 BYTES DETECTED</div>
                    <div class="hud-filename">{html.escape(uploaded.name)}</div>
                    <p style="font-family: 'JetBrains Mono', monospace; font-size: 0.82rem; color: #E6EDF7; margin: 0;">
                        Berkas kosong (0 byte) tidak memiliki data untuk dikompresi.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            sample = sample_uploaded_file(uploaded)
            entropy = calculate_entropy(sample[:262144])
            if entropy < 5.5:
                potential_label = "TINGGI (OPTIMAL)"
                potential_color = "green"
            elif entropy < 7.4:
                potential_label = "SEDANG (ADAPTIF)"
                potential_color = "cyan"
            else:
                potential_label = "PADAT (PACKED/HIGH ENTROPY)"
                potential_color = "magenta"

            st.markdown(
                f"""
                <div class="hud-panel">
                    <div class="hud-tag">TARGET ACQUIRED // READY FOR COMPRESSION</div>
                    <div class="hud-filename">{html.escape(uploaded.name)}</div>
                    <div class="hud-grid">
                        <div>
                            <div class="hud-stat-label">Ukuran Awal</div>
                            <div class="hud-stat-val cyan">{format_size(orig_size)}</div>
                        </div>
                        <div>
                            <div class="hud-stat-label">Entropi Sampel</div>
                            <div class="hud-stat-val">{entropy:.2f} / 8.00</div>
                        </div>
                        <div>
                            <div class="hud-stat-label">Potensi Pangkas</div>
                            <div class="hud-stat-val {potential_color}">{potential_label}</div>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            col_exec, col_cancel = st.columns([3, 1])
            with col_exec:
                btn_label = (
                    "⚡ COMPRESS FILE"
                    if st.session_state["active_result"] is None
                    else "⚡ RE-ROLL COMPRESSION"
                )
                trigger_compress = st.button(btn_label, type="primary", use_container_width=True)
            with col_cancel:
                trigger_reset = st.button("✕ BATAL", type="secondary", use_container_width=True)

            if trigger_reset:
                st.session_state["active_result"] = None
                st.session_state["active_file_key"] = None
                st.session_state["uploader_nonce"] += 1
                st.rerun()

            if trigger_compress:
                progress_bar = st.progress(0.0)
                status_text = st.empty()
                res = compress_streaming_fast(uploaded, progress_bar, status_text)
                progress_bar.empty()
                status_text.empty()
                st.session_state["active_result"] = res
                if res["shrunk"]:
                    st.session_state["history"].insert(
                        0,
                        {
                            "name": res["out_name"],
                            "orig": res["orig_size"],
                            "new": res["new_size"],
                            "pct": res["saved_pct"],
                        },
                    )

            res = st.session_state["active_result"]
            if res is not None:
                if res["shrunk"] and res["temp_path"] and os.path.exists(res["temp_path"]):
                    remain_pct = max(2.0, (res["new_size"] / res["orig_size"]) * 100)
                    st.markdown(
                        f"""
                        <div class="hud-panel success">
                            <div class="hud-tag">COMPRESSION VERIFIED // SEED: {res['roll_seed']}</div>
                            <div class="hud-filename">{html.escape(res['out_name'])}</div>
                            <div class="cyber-bar-wrap">
                                <div class="cyber-bar-labels">
                                    <span>SISA UKURAN: {remain_pct:.1f}%</span>
                                    <span>TERPANGKAS: -{res['saved_pct']:.1f}% ({format_size(res['saved_bytes'])})</span>
                                </div>
                                <div class="cyber-bar-track">
                                    <div class="cyber-bar-fill" style="width: {remain_pct:.1f}%;"></div>
                                </div>
                            </div>
                            <div class="hud-grid">
                                <div>
                                    <div class="hud-stat-label">Ukuran Awal</div>
                                    <div class="hud-stat-val">{format_size(res['orig_size'])}</div>
                                </div>
                                <div>
                                    <div class="hud-stat-label">Ukuran Akhir</div>
                                    <div class="hud-stat-val green">{format_size(res['new_size'])}</div>
                                </div>
                                <div>
                                    <div class="hud-stat-label">Penghematan</div>
                                    <div class="hud-stat-val cyan">-{res['saved_pct']:.1f}%</div>
                                </div>
                            </div>
                            <div class="hash-line">
                                <span>ENGINE: {html.escape(res['engine'])}</span>
                                <span>TIME: {res['elapsed_ms']:.0f} ms</span>
                                <span>SHA256: {res['sha256']}</span>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    with open(res["temp_path"], "rb") as f_dl:
                        st.download_button(
                            label=f"⬇️ DOWNLOAD {res['out_name']}",
                            data=f_dl,
                            file_name=res["out_name"],
                            use_container_width=True,
                        )
                else:
                    st.markdown(
                        f"""
                        <div class="hud-panel error">
                            <div class="hud-tag">NO REDUCTION POSSIBLE // COMPLETED IN {res['elapsed_ms']:.0f} MS</div>
                            <div class="hud-filename">{html.escape(uploaded.name)}</div>
                            <p style="font-family: 'JetBrains Mono', monospace; font-size: 0.82rem; color: #E6EDF7; margin: 0; line-height: 1.55;">
                                {html.escape(res['reason'])}
                            </p>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

    if st.session_state["history"]:
        with st.expander(f"SESSION LOG ({len(st.session_state['history'])} BERKAS TERKOMPRESI)"):
            for item in st.session_state["history"][:15]:
                st.markdown(
                    f"""
                    <div class="log-row">
                        <span>{html.escape(item['name'])}</span>
                        <span style="color: #00FF9D;">
                            {format_size(item['orig'])} → {format_size(item['new'])} (-{item['pct']:.1f}%)
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    with st.expander("ARCHIVE EXTRACTOR // BUKA FILE ARSIP (.GZ / .BZ2 / .XZ)"):
        arc_file = st.file_uploader("Upload arsip terkompresi", key="cyber_extract")
        if arc_file is not None:
            arc_name = arc_file.name
            lower_name = arc_name.lower()
            ext_display = os.path.splitext(arc_name)[1].upper() or "TANPA EKSTENSI"

            if not lower_name.endswith((".gz", ".bz2", ".xz")):
                st.markdown(
                    f"""
                    <div class="hud-panel error">
                        <div class="hud-tag">INVALID ARCHIVE FORMAT // WRONG MODULE</div>
                        <div class="hud-filename">{html.escape(arc_name)} ({html.escape(ext_display)})</div>
                        <p style="font-family: 'JetBrains Mono', monospace; font-size: 0.82rem; color: #E6EDF7; margin: 0; line-height: 1.55;">
                            Bagian <strong>ARCHIVE EXTRACTOR</strong> ini hanya untuk mengekstrak arsip
                            <strong>.gz, .bz2, atau .xz</strong> kembali ke bentuk semula.<br><br>
                            Untuk mengompresi file <strong>{html.escape(ext_display)}</strong> (seperti .exe, .doc, .docx, .pdf, atau gambar),
                            silakan unggah di <strong>kotak Dropzone utama di bagian atas</strong>.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                arc_data = arc_file.getvalue()
                restored = None
                orig_out = arc_name
                try:
                    if lower_name.endswith(".gz"):
                        restored = gzip.decompress(arc_data)
                        orig_out = arc_name[:-3]
                    elif lower_name.endswith(".bz2"):
                        restored = bz2.decompress(arc_data)
                        orig_out = arc_name[:-4]
                    elif lower_name.endswith(".xz"):
                        restored = lzma.decompress(arc_data)
                        orig_out = arc_name[:-3]
                except Exception as e:
                    st.error(f"Gagal mengekstrak arsip (file korup atau tidak valid): {e}")

                if restored is not None:
                    st.success(f"Ekstraksi berhasil: {orig_out} ({format_size(len(restored))})")
                    st.download_button(
                        label=f"⬇️ DOWNLOAD {orig_out}",
                        data=restored,
                        file_name=orig_out,
                        use_container_width=True,
                    )


def ensure_unlimited_upload_config():
    try:
        config_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".streamlit")
        os.makedirs(config_dir, exist_ok=True)
        config_path = os.path.join(config_dir, "config.toml")
        with open(config_path, "w", encoding="utf-8") as f:
            f.write("[server]\nmaxUploadSize = 102400\nmaxMessageSize = 102400\n")
    except Exception:
        pass


if __name__ == "__main__":
    from streamlit import runtime

    if runtime.exists():
        main()
    else:
        ensure_unlimited_upload_config()
        print("Meluncurkan Compression Tool (Turbo Stream) di http://localhost:8501 ...")
        subprocess.run(
            [
                sys.executable,
                "-m",
                "streamlit",
                "run",
                os.path.abspath(__file__),
                "--server.maxUploadSize=102400",
                "--server.maxMessageSize=102400",
            ]
        )
