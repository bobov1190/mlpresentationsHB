import os
import build as B
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white

OUT = os.path.join(os.path.dirname(B.HERE), "LLM_GPT_slides_part1_v2.pdf")
B.c = canvas.Canvas(OUT, pagesize=(B.W, B.H))
B.c.setTitle("LLMs and GPT Models")
GREENBG, RED, REDBG = HexColor("#E3F6EA"), HexColor("#D9534F"), HexColor("#FBE9E7")

STATIONS = [
    ("The Task", "What exactly does a language model do?", ""),
    ("Tokens", "How does text become numbers?", ""),
    ("Vectors", "How do numbers get meaning and order?", "linear layer"),
    ("Attention", "How do words look at each other?", "softmax"),
    ("FFNN", "What does each word do with what it saw?", "FFNN"),
    ("The GPT Block", "How do the pieces stack into a full GPT?", ""),
    ("Output and Training", "How do we get a word out, and how does it learn?", "cross-entropy \u00b7 gradient descent"),
    ("Assistant and Limits", "How does GPT become a chat bot, and where does it fail?", ""),
]
SHORT = ["Task", "Tokens", "Vectors", "Attention", "FFNN", "GPT Block", "Training", "Assistant"]


def s_agenda():
    B.title("Agenda: Eight Stations, One Question Each"); B.badge("Agenda", B.ORG)
    B.T(79, 106, "Part 1: stations 1\u20135 (a word becomes a vector, then attention and FFNN)     Part 2: stations 6\u20138 (the full GPT, training, chat)", 12, "C", B.GRAY)
    for i, (name, q, tag) in enumerate(STATIONS):
        y = 118 + i * 41
        B.box(79, y, 30, 30, fill=B.BLUE if i < 5 else B.PUR, r=7)
        B.T(94, y + 21, str(i + 1), 15, "CB", white, "c")
        B.T(125, y + 21, name, 16, "CB", B.TXT)
        B.T(300, y + 21, q, 13.5, "C", B.GRAY)
        if tag:
            w = B.sw(tag, "CB", 12) + 16
            B.chip(881 - w, y + 2, tag, 12, fill=GREENBG, stroke=B.GRN, tc=B.GRN, f="CB", h=26)
        B.c.setStrokeColor(B.LINE); B.c.setLineWidth(0.8); B.c.line(79, B.Y(y + 37), 881, B.Y(y + 37))
    B.qa("Where do we use what we already know?",
         "Green tags: FFNN is the thinking part of every block, softmax turns scores into probabilities, cross-entropy and gradient descent train the whole model.",
         y=470, h=58)
    B.page()


def divider2(num, name, question):
    B.box(415, 95, 130, 130, fill=B.MAR, r=26)
    B.T(480, 183, str(num), 56, "CB", white, "c")
    B.T(480, 282, name, 30, "C", B.TXT, "c")
    B.T(480, 320, question, 15, "C", B.GRAY, "c")
    for i, s in enumerate(SHORT):
        x = 79 + i * 101
        now = i + 1 == num
        fill = B.MAR if now else (B.BLUE if i + 1 < num else HexColor("#ECEEF1"))
        B.box(x, 384, 92, 34, fill=fill, r=8)
        B.T(x + 46, 406, s, 12, "CB", white if (now or i + 1 < num) else B.GRAY, "c")
        if now:
            B.T(x + 46, 438, "you are here", 11, "CB", B.MAR, "c")
    B.page()


def s_needs():
    B.title("What a Better Model Needs"); B.badge("Meet the Task", B.MAR)
    B.bullets(["The counting table has four weaknesses. Each one is fixed by one station of this lecture"], size=15.5)
    rows = [("It works on exact words, not on numbers", "turn text into numbers", 2, "Tokens"),
            ("Every word is unrelated: \u201cdog\u201d tells it nothing about \u201ccat\u201d", "numbers where similar words are close", 3, "Vectors"),
            ("It sees only the last word", "let every word look at all earlier words", 4, "Attention"),
            ("It only looks things up, it does not compute", "a small network that processes the mix", 5, "FFNN")]
    B.T(79, 180, "weakness of the table", 13, "C", B.GRAY); B.T(410, 180, "what we need", 13, "C", B.GRAY); B.T(730, 180, "fixed in", 13, "C", B.GRAY)

    def centered(x, y, h, txt, mw, col, f):
        lines = B.wrap(txt, f, 14, mw)
        lead = 17
        ty = y + (h - len(lines) * lead) / 2 + 13
        for ln in lines:
            B.T(x, ty, ln, 14, f, col); ty += lead

    for i, (bad, need, n, name) in enumerate(rows):
        y = 190 + i * 58
        B.box(79, y, 300, 46, fill=REDBG, stroke=RED, r=8); centered(92, y, 46, bad, 280, RED, "CB")
        B.arrow(384, y + 23, 405, y + 23, B.GRAY, 1.8, 7)
        B.box(410, y, 290, 46, fill=GREENBG, stroke=B.GRN, r=8); centered(423, y, 46, need, 270, B.GRN, "CB")
        B.box(724, y, 157, 46, fill=B.PUR, r=8)
        B.T(802, y + 28, "Station %d \u00b7 %s" % (n, name), 14, "CB", white, "c")
    B.qa("Do we need one big new idea?",
         "No: four small pieces. You already know one of them (FFNN), and each of the others gets its own station.")
    B.page()


if __name__ == "__main__":
    B.title_slide()
    s_agenda()
    divider2(1, "The Task", "What exactly does a language model do?")
    B.s_phone(); B.s_task(); B.s_generate(); B.s_llm_gpt(); B.s_bigram(); B.s_break(); s_needs()
    divider2(2, "Tokens", "How does text become numbers?")
    B.s_numbers(); B.s_units(); B.s_bpe(); B.s_langs(); B.s_vocab(); B.s_special(); B.s_context(); B.s_next()
    B.c.save()
    print("saved", OUT)
