from dotenv import load_dotenv
load_dotenv()
import streamlit as st
import os

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


# ------------------------------------------
# 1. LLMに問い合わせる関数
# ------------------------------------------
def call_llm(user_text, expert_type):

    # 専門家ごとのシステムメッセージ
    system_messages = {
        "法務専門家": "あなたは企業法務の専門家です。法律的な観点から正確で根拠のあるアドバイスを提供してください。",
        "会計専門家": "あなたは会計・税務の専門家です。数字に強く、会計基準や税務の視点から正確に説明してください。",
        "人事専門家": "あなたは企業人事の専門家です。労務管理、採用、組織開発の視点から実務的なアドバイスをしてください。"
    }

    llm = ChatOpenAI(model="gpt-4o-mini")

    template = ChatPromptTemplate.from_messages([
        ("system", system_messages[expert_type]),
        ("user", "{text}")
    ])

    prompt = template.format_messages(text=user_text)

    response = llm.invoke(prompt)
    return response.content


# ------------------------------------------
# 2. Streamlit UI
# ------------------------------------------
st.title("💼 企業専門家アシスタント（LLM）")
st.write("法務・会計・人事の専門家として、あなたの質問に回答します。")

# ラジオボタン（専門家選択）
expert = st.radio(
    "専門家の種類を選んでください：",
    ["法務専門家", "会計専門家", "人事専門家"]
)

# 入力フォーム
user_input = st.text_input("質問を入力してください：")

# 送信ボタン
if st.button("送信"):
    if user_input:
        answer = call_llm(user_input, expert)
        st.subheader("【回答】")
        st.write(answer)
    else:
        st.warning("質問を入力してください。")
