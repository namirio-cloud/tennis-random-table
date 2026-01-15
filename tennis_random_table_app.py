import streamlit as st  # Streamlitライブラリをインポート
import random  # 乱数生成用ライブラリをインポート
import itertools  # イテレータ操作用ライブラリをインポート（未使用）
import pandas as pd  # データフレーム操作用ライブラリをインポート

st.set_page_config(page_title="テニス乱数表", page_icon="🎾", layout="wide")  # ページ設定（タイトル、アイコン、レイアウト）

st.title("🎾 テニス ダブルス 乱数表")  # アプリのメインタイトルを表示

if "players" not in st.session_state:  # セッション状態にplayersが存在しない場合
    st.session_state.players = []  # 空のプレーヤーリストを初期化

st.sidebar.header("プレーヤー登録")  # サイドバーにヘッダーを表示
new_player = st.sidebar.text_input("プレーヤー名を入力")  # プレーヤー名入力欄を表示し、入力値を取得
if st.sidebar.button("追加"):  # 「追加」ボタンがクリックされた場合
    if new_player and new_player not in st.session_state.players:  # 入力があり、かつ未登録の場合
        st.session_state.players.append(new_player)  # プレーヤーリストに追加
        st.sidebar.success(f"{new_player} を追加しました")  # 成功メッセージを表示
    elif new_player in st.session_state.players:  # 既に登録済みの場合
        st.sidebar.warning("既に登録されています")  # 警告メッセージを表示

st.sidebar.subheader("登録済みプレーヤー")  # サイドバーにサブヘッダーを表示
for i, player in enumerate(st.session_state.players):  # プレーヤーリストをインデックス付きでループ
    col1, col2 = st.sidebar.columns([3, 1])  # サイドバーを3:1の比率で2列に分割
    col1.write(f"{i+1}. {player}")  # 左列にプレーヤー名を番号付きで表示
    if col2.button("削除", key=f"del_{i}"):  # 右列に削除ボタンを表示（一意のキーを設定）
        st.session_state.players.pop(i)  # 該当プレーヤーをリストから削除
        st.rerun()  # アプリを再実行して画面を更新

if st.sidebar.button("全員削除"):  # 「全員削除」ボタンがクリックされた場合
    st.session_state.players = []  # プレーヤーリストを空にする
    st.rerun()  # アプリを再実行して画面を更新

st.header("乱数表生成")  # メインエリアにヘッダーを表示
num_games = st.slider("ゲーム数", min_value=1, max_value=10, value=5)  # ゲーム数選択スライダー（1〜10、初期値5）

if len(st.session_state.players) < 4:  # プレーヤーが4人未満の場合
    st.warning("ダブルスには最低4人のプレーヤーが必要です")  # 警告メッセージを表示
else:  # 4人以上の場合
    if st.button("乱数表を生成", type="primary"):  # 「乱数表を生成」ボタンがクリックされた場合
        players = st.session_state.players.copy()  # プレーヤーリストのコピーを作成
        results = []  # 結果を格納するリストを初期化
        prev_pairs = set()  # 前回のペアを格納するセットを初期化
        
        for game_num in range(1, num_games + 1):  # 1からゲーム数までループ
            max_attempts = 100  # 最大試行回数を設定
            for _ in range(max_attempts):  # 最大試行回数までループ
                random.shuffle(players)  # プレーヤーリストをランダムにシャッフル
                team_a = tuple(sorted([players[0], players[1]]))  # 最初の2人をソートしてチームAに
                team_b = tuple(sorted([players[2], players[3]]))  # 次の2人をソートしてチームBに
                current_pairs = {team_a, team_b}  # 現在のペアをセットに格納
                
                if not current_pairs & prev_pairs:  # 前回のペアと重複がない場合
                    break  # ループを抜ける
            
            prev_pairs = current_pairs  # 現在のペアを前回のペアとして保存
            
            results.append({  # 結果リストに辞書形式で追加
                "ゲーム": game_num,  # ゲーム番号
                "チームA": f"{players[0]} / {players[1]}",  # チームAのメンバー
                "チームB": f"{players[2]} / {players[3]}",  # チームBのメンバー
                "休憩": ", ".join(players[4:]) if len(players) > 4 else "-"  # 5人目以降は休憩、4人なら「-」
            })
        
        df = pd.DataFrame(results)  # 結果リストからデータフレームを作成
        st.dataframe(df, use_container_width=True, hide_index=True)  # データフレームを表形式で表示
        
        st.subheader("詳細表示")  # サブヘッダーを表示
        for r in results:  # 結果リストをループ
            st.markdown(f"""
            **ゲーム {r['ゲーム']}**  
            🔵 チームA: **{r['チームA']}**  
            🔴 チームB: **{r['チームB']}**  
            ⏸️ 休憩: {r['休憩']}
            ---
            """)  # 各ゲームの詳細をマークダウン形式で表示
