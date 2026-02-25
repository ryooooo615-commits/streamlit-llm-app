import streamlit as st
import os
from dotenv import load_dotenv

# LangChainライブラリの読み込み
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage

# .envファイルから環境変数を読み込む
load_dotenv()

def get_llm_response(input_text: str, expert_choice: str) -> str:
    """
    入力テキストとラジオボタンの選択値を引数として受け取り、
    LLMからの回答を戻り値として返す関数
    """
    # 選択された専門家に応じてシステムメッセージを変更する
    if expert_choice == "プログラミング専門家":
        system_content = "あなたは経験豊富なプログラミング専門家です。コード例を交えて、論理的で分かりやすく回答してください。"
    elif expert_choice == "料理の専門家":
        system_content = "あなたは三ツ星レストランのシェフであり、料理の専門家です。美味しく作るコツやレシピを丁寧にアドバイスしてください。"
    elif expert_choice == "フィットネス専門家":
        system_content = "あなたはプロのパーソナルトレーナーです。健康や運動に関する安全で効果的なアドバイスを提供してください。"
    else:
        system_content = "あなたは親切なAIアシスタントです。"

    # モデルの初期化 (環境変数 OPENAI_API_KEY が自動で読まれます)
    chat = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

    # メッセージのリストを作成
    messages = [
        SystemMessage(content=system_content),
        HumanMessage(content=input_text)
    ]

    # LangChainを使ってLLMにプロンプトを渡し、回答を取得
    response = chat(messages)
    
    return response.content

def main():
    st.set_page_config(page_title="専門家AIアシスタント", page_icon="🤖")
    
    st.title("専門家AIアシスタント 🤖")
    
    # Webアプリの概要や操作方法を明示するテキストを表示
    st.markdown("""
    ### 📝 アプリの概要
    このアプリは、設定した専門家になりきったAI（LLM）に質問や相談ができるアシスタントアプリです。
    LangChainを利用してLLMと通信を行っています。
    
    ### 💡 操作方法
    1. **専門家の種類を選択**: 下記のラジオボタンから、回答してほしい専門家のキャラクターを選びます。
    2. **質問を入力**: テキスト入力フォームに質問や相談したい内容を入力します。
    3. **送信**: 「送信」ボタンを押すと、専門家AIからの回答が画面上に表示されます。
    """)
    st.divider()
    
    # 専門家の種類を選択するラジオボタン
    expert_choice = st.radio(
        "専門家の種類を選択してください:",
        ("プログラミング専門家", "料理の専門家", "フィットネス専門家")
    )
    
    st.write("") # スペース調整
    
    # 入力フォームを1つ用意
    with st.form("llm_form"):
        user_input = st.text_area("質問や相談したい内容を入力してください:", height=100)
        submitted = st.form_submit_button("送信")
        
        if submitted:
            if user_input.strip() == "":
                st.warning("テキストを入力してください。")
            else:
                with st.spinner("思考中..."):
                    try:
                        # 入力テキストとラジオボタンの選択値を引数として関数を呼び出す
                        answer = get_llm_response(user_input, expert_choice)
                        st.success("回答の生成が完了しました！")
                        st.write("### AIからの回答")
                        st.write(answer)
                    except Exception as e:
                        st.error(f"エラーが発生しました。\n詳細: {e}")

if __name__ == "__main__":
    main()