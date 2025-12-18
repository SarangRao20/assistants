import openai

api_key = open("api_key","r").read()

openai.api_key = api_key

response = openai.ChatCompletion.create(
    model = "gpt-3.5-turbo",

    message =[
        {"role": "user", "content": "what is the differendce between celsius and fahrenheit?"}
    ]


)