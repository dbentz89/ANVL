import subprocess

def get_gpu_telemetry():
    flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    try:
        out = subprocess.check_output(
            [
                "nvidia-smi",
                "--query-gpu=name,temperature.gpu,memory.total,memory.used,memory.free,utilization.gpu",
                "--format=csv,noheader,nounits",
            ],
            creationflags=flags,
            text=True,
            timeout=3,
        ).strip().splitlines()[0]
        name, temp_c, total_mb, used_mb, free_mb, util_pct = [x.strip() for x in out.split(",")]
        total_gb = round(int(total_mb) / 1024, 2)
        free_gb = round(int(free_mb) / 1024, 2)
        return {
            "gpu_name": name,
            "temp_c": int(temp_c),
            "vram_total_mb": int(total_mb),
            "vram_used_mb": int(used_mb),
            "vram_free_mb": int(free_mb),
            "vram_total_gb": total_gb,
            "vram_free_gb": free_gb,
            "vram_usable_gb": round(max(0.0, total_gb - 0.75), 2),
            "util_pct": int(util_pct),
            "detected": True,
        }
    except Exception:
        return {"detected": False, "vram_total_gb": 16.0, "vram_usable_gb": 15.25}