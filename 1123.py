from google import genai

with open("GEMINI_API_KEY.txt", "r") as f:
    api_key = f.read().strip()


client = genai.Client(api_key=api_key)
print("+------------------------")
print("+Gemini AI---------------")
print("+打q就離開----------------")
print("-------------------------")

while True:
    I = input("李敬華說：")
    if I == 'q':
        break

    print("小G:", end="", flush=True)

    # 串流：每個 chunk 是一小段回應文字
    for chunk in client.models.generate_content_stream(
        model="gemini-3.5-flash",
        contents=I,
    ):
        if chunk.text:
            print(chunk.text, end="", flush=True)

    print()  # 回答結束後換行


