
videos=[{"title":"동문 주변 맛집","views":2025106094,"likes":1000,"saved":True},
{"title": "응정 2학년의 하루 VLOG", "views": 54000, "likes": 1800, "saved": False},
{"title": "GLC 동아리 홍보", "views": 210000, "likes": 9200, "saved": True},
{"title": "응정 개강총회 3월 18일 18시 양푼이 주막", "views": 330000, "likes": 90000, "saved":
False},
{"title": "진로특강 3월 24일 11:30 이윤재관 801호", "views": 870000, "likes": 31300, "saved":
True},]

if __name__=="__main__":
    print("Youtube Analyzer")
#문제 1
    for video in videos:
        print(video["title"],video["views"])
#문제 A2
    for video in videos:
        if video["views"] >= 100000:
            print(video["title"])
#문제 A3
    for video in videos:
        like_ratio = (video['likes'] / video['views']) * 100
        print(f"{video['title']}의 좋아요율: {like_ratio:.2f}%")
#문제 A4    
    saved_videos = []
    for video in videos:
        if video["saved"]:
            saved_videos.append(video["title"])
    print(saved_videos)
#문제 A5    
    total_views = 0
    for video in videos:
        total_views += video["views"]
    print(f"전체 조회수: {total_views}")
#문제 A6
    max_views = 0
    max_title = ""
    for video in videos:
        if video["views"] > max_views:
            max_views = video["views"]
            max_title = video["title"]
    print(max_title)   

#문제 B4
    saved_videos = [video["title"] for video in videos if video["saved"]]
    print(saved_videos)
#문제 B5
    total_views = sum([video["views"] for video in videos])
    print(f"전체 조회수: {total_views}")
#문제 B6
    max_views = max([video["views"] for video in videos])
    max_title = [video["title"] for video in videos if video["views"] == max_views][0]
    print(max_title)   

video_dict={
    "동문 주변 맛집":{"views":2025106094,"likes":1000,"saved":True},
    "응정 2학년의 하루 VLOG":{"views":54000,"likes":1800,"saved":False},
    "GLC 동아리 홍보":{"views":210000,"likes":9200,"saved":True},
    "응정 개강총회 3월 18일 18시 양푼이 주막":{"views":330000,"likes":90000,"saved":False},
    "진로특강 3월 24일 11:30 이윤재관 801호":{"views":870000,"likes":31300,"saved":True},
}

if __name__=="__main__":
    print("Youtube Analyzer")
#문제 C1
    for title, info in video_dict.items():
        print(title, info["views"])
#문제 C2
    for title, info in video_dict.items():
        if info["views"] >= 100000:
            print(title)
#문제 C3
    for title, info in video_dict.items():
        like_ratio = (info['likes'] / info['views']) * 100
        print(f"{title}의 좋아요율: {like_ratio:.2f}%")
#문제 C4
    saved_videos = []
    for title, info in video_dict.items():
        if info["saved"]:
            saved_videos.append(title)
    print(saved_videos)
#문제 C5
    total_views = 0
    for title, info in video_dict.items():
        total_views += info["views"]
    print(f"전체 조회수: {total_views}")
#문제 C6
    max_views = 0
    max_title = ""
    for title, info in video_dict.items():
        if info["views"] > max_views:
            max_views = info["views"]
            max_title = title
    print(max_title)

from munch import Munch
munch_dict = {title: Munch(info) for title, info in video_dict.items()}

if __name__=="__main__":
    print("Youtube Analyzer")

#문제 D1
    for title, info in munch_dict.items():
        print(title, info.views)
#문제 D2
    for title, info in munch_dict.items():
        if info.views >= 100000:
            print(title)
#문제 D3
    for title, info in munch_dict.items():
        like_ratio = (info.likes / info.views) * 100
        print(f"{title}의 좋아요율: {like_ratio:.2f}%")
#문제 D4
    saved_videos = []
    for title, info in munch_dict.items():
        if info.saved:
            saved_videos.append(title)
    print(saved_videos)
#문제 D5
    total_views = 0
    for title, info in munch_dict.items():
        total_views += info.views
    print(f"전체 조회수: {total_views}")
#문제 D6
    max_views = 0
    max_title = ""
    for title, info in munch_dict.items():
        if info.views > max_views:
            max_views = info.views
            max_title = title
    print(max_title)