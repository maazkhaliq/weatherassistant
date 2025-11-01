from langgraph.prebuilt import create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI
import requests
import streamlit as st

llm=ChatGoogleGenerativeAI(
    api_key="AIzaSyDmzIY58PLaQq3PpRnGcyy09SHTQ2FqLt0",
    model="gemini-2.5-flash",
    temperature=0,
    max_tokens=None,
    max_retries=2
)

st.title("Weather Telling Agent.")
st.write("This App Demonstrates An Information Agent.")


def get_weather(city : str) -> str:
    """Get weather for required city"""
    api_key="645cf17cec2a9158a750ab4e09085cc5"
    base_url="https://api.openweathermap.org/data/2.5/weather"
    import requests
    response=requests.get(f"{base_url}?q={city}&appid={api_key}&units=metric")
    data=response.json()

    
    if data.get("cod") != 200:
        return f"city {city} not found or invalid."
    return f"The Weather in {city} is {data['weather'][0]['description']} with {data['main']['temp']} °C temperature."


agent=create_react_agent(
    model=llm,
    tools=[get_weather],
    prompt="You are a weather informational agent who only answers related to the field and excuse from anyother queries."
)


user_input=st.text_input("Ask a question:")
if st.button("Submit"):
    with st.spinner("Agent is thinking. . ."):
        response=agent.invoke(
            {"messages": [{"role":"user" , "content" : user_input}]}
        )

        st.write(response["messages"][-1].content)
