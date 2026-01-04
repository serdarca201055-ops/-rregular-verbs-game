import streamlit as st
import random

st.title("IRREGULAR VERBS GAME")

verbs = {
    "go": ("went", "gone"),
    "see": ("saw", "seen"),
    "come": ("came", "come"),
    "eat": ("ate", "eaten"),
    "take": ("took", "taken"),
    "write": ("wrote", "written"),
    "run": ("ran", "run"),
    "drink": ("drank", "drunk"),
    "be": ("been","been"),
    "was": ("were","were"),
    "beat": ("beat","beaten"),
    "become": ("become","became"),
    "begin": ("began","begun"),
    "bend": ("bent","bent"),
    "bet": ("bet","bet"),
    "bite": ("bit","bitten"),
    "blow": ("blew","blown"),
    "break": ("broke","broken"),
    "bring": ("brought","brought"),
    "build": ("built","built"),
    "buy": ("bought","bought"),
    "catch": ("caught","caught"),
    "choose": ("chose","chosen"),
    "cost": ("cost","cost"),
    "cut": ("cut","cut"),
    "deal": ("dealt","dealt"),
    "dig": ("dug","dug"),
    "draw": ("drew","drawn"),
    "dream": ("dreamt","dreamt"),
    "drive": ("drove","driven"),
    "fall": ("fell","fallen"),
    "feed": ("fed","fed"),
    "feel": ("felt","felt"),
    "fight": ("fought","fought"),
    "find": ("found","found"),
    "fly": ("flew","flown"),
    "forget": ("forgot","forgotten"),
    "forgive": ("forgave","forgiven"),
    "freeze": ("froze","frozen"),
    "get": ("got","got"),
    "grow": ("grew","grown"),
    "hang": ("hung","hung"),
    "have": ("had","had"),
    "hear": ("heard","heard"),
    "hide": ("hid","hidden"),
    "hit": ("hit","hit"),
    "hold": ("held","held"),
    "hurt": ("hurt","hurt"),
    "keep": ("kept","kept"),
    "know": ("knew","known"),
    "lay": ("laid","laid"),
    "lead": ("led","led"),
    "leave": ("left","left"),
    "lend": ("lent","lent"),
    "let": ("let","let"),
    "lie": ("lay","lain"),
    "lose": ("lost","lost"),
    "make": ("made","made"),
    "mean": ("meant","meant"),
    "meet": ("met","met"),
    "pay": ("paid","paid"),
    "put": ("put","put"),
    "read": ("read","read"),
    "ride": ("rode","ridden"),
    "ring": ("rang","rung"),
    "rise": ("rose","risen"),
    "say": ("said","said"),
    "sell": ("sold","sold"),
    "send": ("sent","sent"),
    "set": ("set","set"),
    "shake": ("shook","shaken"),
    "shine": ("shone","shone"),
    "shoot": ("shot","shot"),
    "show": ("showed","shown"),
    "shut": ("shut","shut"),
    "sing": ("sang","sung"),
    "sit": ("sat","sat"),
    "sleep": ("slept","slept"),
    "speak": ("spoke","spoken"),
    "spend": ("spent","spent"),
    "stand": ("stood","stood"),
    "steal": ("stole","stolen"),
    "swim": ("swam","swum"),
    "teach": ("taught","taught"),
    "tell": ("told","told"),
    "think": ("thought","thought"),
    "throw": ("threw","thrown"),
    "understand": ("understood","understood")

}

if "verb" not in st.session_state:
    st.session_state.verb = random.choice(list(verbs.keys()))
    st.session_state.score = 0

verb = st.session_state.verb
past, ppart = verbs[verb]

st.subheader(f"Verb: *{verb}*")

user_past = st.text_input("2. hali (Past):")
user_ppart = st.text_input("3. hali (Past Participle):")

if st.button("Kontrol Et"):
    if user_past == past and user_ppart == ppart:
        st.success("Doğru! 🔥")
        st.session_state.score += 1
    else:
        st.error(f"Yanlış ❌ Doğrusu: {past} - {ppart}")

    st.session_state.verb = random.choice(list(verbs.keys()))

st.write("Skor:", st.session_state.score)