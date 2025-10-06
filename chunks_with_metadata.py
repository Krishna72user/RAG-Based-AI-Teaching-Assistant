import os
import json

jsons = os.listdir("D:\\RAG_Based_Assistant\\json_chunks")

i = 0
for js in jsons:
    i+=1
    if i!=6 : continue
    with open(f"json_chunks/{js}",'r') as f:
        chunks = json.load(f)
    text = ""
    for chunk in chunks:
        text+=chunk['text']
    
    dictionary = {"chunks":chunks,"text":text}
    json.dump(dictionary,open(f"json_chunks/{js}",'w'))
    break
