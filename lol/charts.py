import matplotlib.pyplot as plt 
import matplotlib.ticker as mticker

print("Social Media Trends Dashboard")

days = ["mon","tue","wed","thu","fri","sat","sun"]

instagram = [12400, 15300, 13800, 16200, 18900, 24100, 21500]

youtube = [8900, 9200, 11500, 10800, 13200, 17600, 16100]

twitter = [6700, 7800, 6900, 8400, 9100, 7200,6500]

tiktok = [19200, 21400, 18700, 22800, 27300, 31500, 28900]

platforms = {
    "instagram": (instagram,"#E1306C"),
    "youtube": (youtube, "#ff0000"),
    "twitter":(twitter, "#1DA1F2"),
    "tiktok":(tiktok, "#000000")
}

print("weekly post counts")
print(f"{'Platfrom':<12} {'mon':>6} {'tue':>6} {'wed':6} {'tue':>6} {'fri':>6} {'sat':>6} {'sun':>6} {'total':>8}")
print("-"*72)
totals = {}
for name, (data,_) in platforms.items():
    total = sum(data)
    totals[name]= total
    row = f"{name:<12}"+"".join(f"{v:6}" for v in data)+ f"{total:8,}"
    print(row)























