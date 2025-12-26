from pytube import YouTube

url = input("YouTube link: ")
yt = YouTube(url)
yt.streams.get_highest_resolution().download()

print("Yuklandi")
