from utils import run_llama

def linkedin_post(topic):
    prompt = f"Write a professional LinkedIn post about:\n{topic}"
    return run_llama(prompt)

if __name__ == "__main__":
    topic = input("Business topic: ")
    print(linkedin_post(topic))
