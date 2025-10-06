import subprocess
import os

source_dir = "D:\\RAG_Based_Assistant\\Dataset\\mp4"
dest_dir = "D:\\RAG_Based_Assistant\\video_mp3s"
files = os.listdir(source_dir)

for file in files:
    title = file.split(".")[0]
    command = ["ffmpeg","-i", os.path.join(source_dir,file) ,f"{dest_dir}\\{title}.mp3"]
    subprocess.run(command)

print("All files are converted")

# Retrieve sample 10 sec audion
# Example command :  ffmpeg -t 5 -i input.flv output1.mp4 

# title = files[0].split(".")[0]
# command = ['ffmpeg', '-t' ,'10', '-i' , os.path.join(source_dir,files[0]), f"{dest_dir}\\1_sample.mp3"]
# subprocess.run(command)