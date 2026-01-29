from mic import rec_audio, speech_to_text
from actions import execute
from brain import ask_llama, extract_json

print("Voice assistant Running...")
print("Say exit to quit")

while True:
    print("Listening...")
    rec_audio()

    user_text=speech_to_text()

    print("You Said:",user_text)

    if user_text.lower() == "exit":
        print("Goodbye folk!!!")
        break
    
    raw=ask_llama(user_text)
    print("LLaMa:",raw)

    command = extract_json(raw)

    if command is None:
        print("Could not Understand the command, just say it slow and steady")
        continue
    
    execute(command["action"],command["target"])

    
    

    