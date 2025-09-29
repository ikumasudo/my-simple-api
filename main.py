from fastapi import FastAPI

# FastAPIのインスタンスを作成
app = FastAPI()

# ルートURL ("/") へのGETリクエストを処理する関数を定義
@app.get("/")
async def root():
    """
    ルートエンドポイント。Hello Worldメッセージを返す。
    """
    return {"message": "Hello, World"}