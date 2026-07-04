import csv
import sys


def load_csv(filepath: str) -> dict[str, str]:
    """读取 CSV，返回 {bvid: title}。"""
    with open(filepath, encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        return {row["BV号"]: row["标题"] for row in reader}


def main():
    if len(sys.argv) != 3:
        print(f"用法: python diff.py <CSV文件A> <CSV文件B>")
        sys.exit(1)

    file_a, file_b = sys.argv[1], sys.argv[2]

    print(f"读取 {file_a} ...")
    a = load_csv(file_a)
    print(f"读取 {file_b} ...")
    b = load_csv(file_b)

    bvids_a = set(a)
    bvids_b = set(b)

    only_a = bvids_a - bvids_b
    only_b = bvids_b - bvids_a
    common = bvids_a & bvids_b

    with open("diff_only_in_videos.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["BV号", "标题"])
        for bvid in sorted(only_a):
            writer.writerow([bvid, a[bvid]])

    with open("diff_only_in_fav.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["BV号", "标题"])
        for bvid in sorted(only_b):
            writer.writerow([bvid, b[bvid]])

    with open("diff_common.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["BV号", "标题"])
        for bvid in sorted(common):
            writer.writerow([bvid, a[bvid]])

    print(f"\n{file_a}: {len(a)} 个视频")
    print(f"{file_b}: {len(b)} 个视频")
    print(f"交集: {len(common)} 个")
    print(f"仅在 {file_a} 中: {len(only_a)} 个  -> diff_only_in_videos.csv")
    print(f"仅在 {file_b} 中: {len(only_b)} 个  -> diff_only_in_fav.csv")
    print(f"两方共有: {len(common)} 个              -> diff_common.csv")


if __name__ == "__main__":
    main()
