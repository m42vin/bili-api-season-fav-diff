import asyncio
import csv
import json

from bilibili_api import favorite_list, Credential

with open("config.json", encoding="utf-8") as f:
    _config = json.load(f)

SESSDATA = _config["sessdata"]
UID = _config["uid"]
TARGET_MEDIA_ID = _config.get("media_id") or None


async def get_all_favorite_content(media_id: int, credential: Credential) -> list[dict]:
    """获取某个收藏夹的全部内容，自动翻页。"""
    all_medias = []
    page = 1
    while True:
        result = await favorite_list.get_video_favorite_list_content(
            media_id=media_id, page=page, credential=credential
        )
        all_medias.extend(result["medias"])
        if not result["has_more"]:
            break
        page += 1
    return all_medias


def export_csv(medias: list[dict], filepath: str):
    """将收藏夹视频导出为 CSV。"""
    with open(filepath, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["序号", "BV号", "标题"])
        for i, m in enumerate(medias, 1):
            writer.writerow([i, m["bvid"], m["title"]])


async def main():
    credential = Credential(sessdata=SESSDATA)

    fav_result = await favorite_list.get_video_favorite_list(uid=UID, credential=credential)
    favs = fav_result["list"]
    print(f"共 {len(favs)} 个收藏夹\n")

    for fav in favs:
        media_id = fav["id"]
        title = fav["title"]
        count = fav["media_count"]

        if TARGET_MEDIA_ID is not None and media_id != TARGET_MEDIA_ID:
            continue

        print(f"[{title}] 共 {count} 个视频，正在获取...")
        medias = await get_all_favorite_content(media_id, credential)
        safe_name = title.replace("/", "_").replace(" ", "_")
        filename = f"fav_{media_id}_{safe_name}.csv"
        export_csv(medias, filename)
        print(f"  已导出 {len(medias)} 个视频 -> {filename}")

    print("\n全部导出完成")


asyncio.run(main())
