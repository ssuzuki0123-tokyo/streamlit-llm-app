from dotenv import load_dotenv
load_dotenv()

# タイトル
import streamlit as st
st.title("LLM App")

# 入力フォームを用意
input_text = st.text_input(label="質問を入力してください")

# 専門家を選択
st.divider()
selected_item = st.radio(
    "回答を依頼する専門家を選択したうえで、「質問を送信」ボタンを押してください",
    ["専門家1: 子どもの栄養・発育に関する専門家", "専門家2: 料理に関する専門家"]
)

# ラジオボタンの選択によって処理を分岐
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.5) 

def get_response(input_text, selected_item):
    if selected_item == "専門家1: 子どもの栄養・発育に関する専門家":
        system_message = (
            "あなたは子どもの栄養・発育に関する専門家です。"
            "子どもの健康的な食生活や成長に関する質問に対して、"
            "100文字程度でアドバイスを提供してください。"
        )
    else:
        system_message = (
            "あなたは料理に関する専門家です。"
            "様々な料理のレシピや調理方法に関する質問に対して、"
            "100文字程度でアドバイスを提供してください。"
        )    
    messages = [
    SystemMessage(content=system_message),
    HumanMessage(content=input_text)
    ]
    result = llm(messages)
    return result

if st.button("質問を送信"):
    st.divider()
    response = get_response(input_text, selected_item)
    st.write(f"**回答:** {response.content}")

