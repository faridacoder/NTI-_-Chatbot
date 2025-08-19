#import os
#from together import Together
#from dotenv import load_dotenv


#load_dotenv()


#api_key = os.getenv("TOGETHER_API_KEY")


#client = Together(api_key=api_key)


#response = client.chat.completions.create(
    #model="meta-llama/Llama-3.3-70B-Instruct-Turbo-Free",
    #messages=[
        #{"role": "user", "content": "What is the capital of France?"}
    #]
#)

#print(response.choices[0].message.content)



from cohere import ClientV2

client = ClientV2(api_key="kZeg4ZxX0jLcfpl25Vrr0nyHpNH91gDnGT6ipqpQ")        
client.chat_stream(
	model="command-a-03-2025",
	messages=[],
	temperature=0.3
)