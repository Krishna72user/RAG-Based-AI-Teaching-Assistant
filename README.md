# How to use RAG Based AI Teaching Assistant on your own data
## **Step - 1** : Collect your videos
### Move all videos to the videos folder
## **Step - 2** : Convert to mp3
### Convert all the videos to mp3 by running **convert_to_mp3.py**
## **Step - 3** : Convert the mp3s to text.
### Convert all the mp3s to json using **openai-whisper** by running **speech_to_text_and_chunking.py**
## **Step - 4** : Add metadata to jsons.
### Add metadata to jsons by running **chunks_with_metadata.py**
## **Step - 5** : Convert chunks to vectors(Embeddings)
### Convert and save all the embedded chunks to a CSV by running **embedding.py**
## **Step - 6** : Prompt Generation and feeding to LLM
### Read the CSV file and load it to the memory .Then create a relevant prompt as per user query and feed to to the LLM by running **inference.py**

**Responses are saved to response.md**
