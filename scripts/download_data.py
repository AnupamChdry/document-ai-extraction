import json
from pathlib import Path

from datasets import load_dataset

SAMPLES = Path("data/samples")


def main() -> None:
    ds = load_dataset("naver-clova-ix/cord-v2")
    print(ds)  # note the real split sizes
    SAMPLES.mkdir(parents=True, exist_ok=True)
    for i in range(5):
        ex = ds["train"][i]
        ex["image"].convert("RGB").save(SAMPLES / f"train_{i:03d}.jpg", quality=90)
        gt = json.loads(ex["ground_truth"])
        (SAMPLES / f"train_{i:03d}.json").write_text(json.dumps(gt, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
