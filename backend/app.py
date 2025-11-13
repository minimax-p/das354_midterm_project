from flask import Flask
import os
<<<<<<< HEAD
import random
from datetime import datetime
=======
>>>>>>> c7a86e1 (Retry because I forgot to take screenshots)

app = Flask(__name__)
log_path = os.getenv("LOG_PATH", "/logs")

<<<<<<< HEAD
# Fun kaomoji collections
happy_kaomoji = [
    "(◕‿◕)", "ヽ(◠‿◠)ﾉ", "٩(˘◡˘)۶", "(ﾉ◕ヮ◕)ﾉ*:･ﾟ✧",
    "(✿◠‿◠)", "ヾ(⌐■_■)ノ♪", "(•̀ᴗ•́)و", "(ﾉ´ヮ`)ﾉ*: ･ﾟ",
    "＼(＾▽＾)／", "(っ◔◡◔)っ", "ヽ(♡‿♡)ノ", "(ㆁωㆁ)"
]

silly_kaomoji = [
    "(づ｡◕‿‿◕｡)づ", "┬┴┬┴┤(･_├┬┴┬┴", "(╯°□°）╯︵ ┻━┻",
    "¯\\_(ツ)_/¯", "(⊙_⊙)", "(´• ω •`)", "ʕ•ᴥ•ʔ",
    "(｡•́︿•̀｡)", "ಠ_ಠ", "(ง'̀-'́)ง", "~(˘▾˘~)"
]

excited_kaomoji = [
    "＼(≧▽≦)／", "ヾ(＠⌒ー⌒＠)ノ", "☆*:.｡.o(≧▽≦)o.｡.:*☆",
    "ヽ(°〇°)ﾉ", "(ﾉ◕ヮ◕)ﾉ*:･ﾟ✧", "ლ(╹◡╹ლ)",
    "＼(★ω★)／", "(ﾉ≧∀≦)ﾉ", "♪┏(･o･)┛♪"
]

@app.route('/')
def home():
    #kao = random.choice(happy_kaomoji)
    kao = random.choice(happy_kaomoji + excited_kaomoji)
    #return f"Hello from Flask backend of MINH PHAM!\nReload to log your activity!\n{kao}\n"
    return f"Updated Flask backend of MINH PHAM!"
@app.route('/log')
def write_log():
    kao = random.choice(silly_kaomoji + excited_kaomoji)
    with open(f"{log_path}/minh_access.log", "a") as f:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{timestamp} - Flask route /log was accessed {kao} Yay!\n")
    return f"Log entry added! {kao}\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

=======
@app.route('/')
def home():
    return f"Hello from Flask backend of MINH PHAM!"

@app.route('/log')
def write_log():
    with open(f"{log_path}/minh_access.log", "a") as f:
        f.write("Flask route /log was accessed\n")
    return f"Updated Flask backend of MINH PHAM!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
>>>>>>> c7a86e1 (Retry because I forgot to take screenshots)
