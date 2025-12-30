import streamlit as st
import google.generativeai as genai
import os

# ---------------------------------------------------------
# ここにAI Studioの設定を反映させます
# ---------------------------------------------------------
# ページの設定
st.set_page_config(page_title="My AI App", page_icon="🤖")

st.title("感染症法チェック") # アプリのタイトル

# ★重要：ここにAI Studioの「System Instruction」を貼り付けます
SYSTEM_PROMPT = """
あなたは臨床検査技師のサポートAIです。
Name
感染症法チェック (Pathogen Law Checker)
Prompt
検出された菌が日本の感染症法に該当するかどうかを素早く調べられるアプリ
Description
検出された菌やウイルスが日本の『感染症法』のどの分類に該当するかを即座に検索・判定し、届出義務や対応基準を確認できる医療従事者・公衆衛生担当者向けの支援ツールです。AI（Gemini）による詳細解説も搭載しています。

"""

# ---------------------------------------------------------
# アプリの裏側の仕組み（以下は変更不要です）
# ---------------------------------------------------------

# APIキーの読み込み（後で設定画面で入力します）
try:
    genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
except:
    st.error("APIキーが設定されていません。")

# チャット履歴の初期化
if "messages" not in st.session_state:
    st.session_state.messages = []

# 過去の会話を表示
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ユーザーの入力があった時の処理
if prompt := st.chat_input("何でも聞いてください"):
    # ユーザーの入力を表示
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # AIの回答を生成
    with st.chat_message("assistant"):
        try:
            # モデルの準備
            model = genai.GenerativeModel(
                model_name="gemini-1.5-flash",
                system_instruction=SYSTEM_PROMPT
            )
            
            # 会話履歴を含めて送信（簡易的な実装）
            # 正確な履歴維持にはChatSessionを使いますが、まずは単発応答で動かします
            response = model.generate_content(prompt)
            
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
            
        except Exception as e:
            st.error(f"エラーが発生しました: {e}")