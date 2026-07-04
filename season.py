import asyncio
import csv
import json

from bilibili_api import channel_series, Credential

with open("config.json", encoding="utf-8") as f:
    _config = json.load(f)

SESSDATA = _config["sessdata"]
SEASON_ID = _config["season_id"]


async def get_all_videos(series: channel_series.ChannelSeries) -> list[dict]:
    """获取合集中的所有视频，自动翻页，每页 30 个（与网页端一致）。"""
    first_page = await series.get_videos(pn=1, ps=30)
    total = first_page["page"]["total"]
    all_archives = list(first_page["archives"])

    if total <= 30:
        return all_archives

    total_pages = (total + 29) // 30  # 向上取整

    async def fetch_page(pn: int):
        result = await series.get_videos(pn=pn, ps=30)
        return result["archives"]

    tasks = [fetch_page(pn) for pn in range(2, total_pages + 1)]
    results = await asyncio.gather(*tasks)
    for archives in results:
        all_archives.extend(archives)

    return all_archives


def export_csv(videos: list[dict], filepath: str):
    """将视频列表导出为 CSV。"""
    with open(filepath, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["序号", "BV号", "标题"])
        for i, v in enumerate(videos, 1):
            writer.writerow([i, v["bvid"], v["title"]])


async def main():
    credential = Credential(sessdata=SESSDATA)
    series = channel_series.ChannelSeries(
        id_=SEASON_ID,
        type_=channel_series.ChannelSeriesType.SEASON,
        credential=credential,
    )
    all_videos = await get_all_videos(series)
    print(f"共获取 {len(all_videos)} 个视频\n")
    for v in all_videos:
        print(v["bvid"], v["title"])

    export_csv(all_videos, "videos.csv")
    print(f"\n已导出至 videos.csv")


asyncio.run(main())
