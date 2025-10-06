import whisper
import os
import json

model = whisper.load_model("small")  # Load the model

files = os.listdir("D:\\RAG_Based_Assistant\\video_mp3s")

for file in files:
    
    print(file)
    result = model.transcribe(audio=f"video_mp3s/{file}",
                          language = 'hi',task = 'translate') # hi -> hindi, don't need to provide full path in audio
    chunks=[]

    segments = result['segments']

    for segment in segments:
        chunks.append({"start": segment['start'],"end":segment['end'],"text":segment['text']})
    dictionary = {"chunks":chunks,"text":result['text']}
    with open(f"json_chunks/{file.split(".")[0]}.json",'w') as f:
        json.dump(dictionary,f)
    