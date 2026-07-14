import random

import streamlit as st

st.set_page_config(page_title="영단어 게임", page_icon="📚", layout="centered")

QUIZ_ITEMS = [
    ("adventure", "모험", ["여행", "공부", "음악"]),
    ("friendly", "친절한", ["무서운", "빠른", "짧은"]),
    ("improve", "향상시키다", ["멈추다", "잃다", "나누다"]),
    ("discover", "발견하다", ["숨기다", "잊다", "사다"]),
    ("important", "중요한", ["작은", "늦은", "기쁜"]),
    ("prepare", "준비하다", ["포기하다", "기다리다", "자르다"]),
    ("practice", "연습하다", ["쉬다", "먹다", "달리다"]),
    ("beautiful", "아름다운", ["더운", "지루한", "나쁜"]),
    ("remember", "기억하다", ["잊다", "찾다", "보내다"]),
    ("dangerous", "위험한", ["안전한", "편안한", "행복한"]),
]


def reset_quiz() -> None:
    st.session_state["quiz_items"] = random.sample(QUIZ_ITEMS, k=10)
    st.session_state["current_index"] = 0
    st.session_state["score"] = 0
    st.session_state["selected_answer"] = None
    st.session_state["feedback"] = ""
    st.session_state["show_result"] = False


def build_options(correct_meaning: str, wrong_options: list[str]) -> list[str]:
    options = [correct_meaning] + wrong_options
    random.shuffle(options)
    return options


def check_answer() -> None:
    current_item = st.session_state["quiz_items"][st.session_state["current_index"]]
    correct_meaning = current_item[1]
    if st.session_state["selected_answer"] is None:
        st.session_state["feedback"] = "선택지를 골라주세요."
        return

    if st.session_state["selected_answer"] == correct_meaning:
        st.session_state["score"] += 1
        st.session_state["feedback"] = "정답입니다!"
    else:
        st.session_state["feedback"] = f"아쉽네요. 정답은 {correct_meaning}입니다."


def go_next() -> None:
    if st.session_state["current_index"] + 1 < len(st.session_state["quiz_items"]):
        st.session_state["current_index"] += 1
        st.session_state["selected_answer"] = None
        st.session_state["feedback"] = ""
    else:
        st.session_state["show_result"] = True


if "quiz_items" not in st.session_state:
    reset_quiz()

st.title("📚 중학생 영단어 게임")
st.write("영단어의 뜻을 고르면 점수를 얻어요. 10문제를 풀어보세요!")

col1, col2 = st.columns([1, 1])
with col1:
    if st.button("새 게임 시작", use_container_width=True):
        reset_quiz()
with col2:
    if st.button("다시 시작", use_container_width=True):
        reset_quiz()

if st.session_state["show_result"]:
    st.success("게임이 끝났습니다!")
    st.metric("최종 점수", f"{st.session_state['score']}/10")
    if st.session_state["score"] >= 8:
        st.write("훌륭해요! 영어 단어를 잘 알고 있네요.")
    elif st.session_state["score"] >= 5:
        st.write("좋아요! 조금 더 연습하면 더 잘할 수 있어요.")
    else:
        st.write("열심히 공부하면 더 잘할 수 있어요.")
    if st.button("한 번 더 하기"):
        reset_quiz()
else:
    current_item = st.session_state["quiz_items"][st.session_state["current_index"]]
    word = current_item[0]
    correct_meaning = current_item[1]
    wrong_options = current_item[2]
    options = build_options(correct_meaning, wrong_options)

    st.metric("문제", f"{st.session_state['current_index'] + 1}/10")
    st.metric("점수", f"{st.session_state['score']}")

    st.header(f"질문: {word}")
    st.write("이 단어의 뜻은 무엇일까요?")

    selected = st.radio("선택하세요", options, key="selected_answer")

    if st.button("정답 확인", type="primary"):
        check_answer()

    if st.session_state["feedback"]:
        if st.session_state["feedback"].startswith("정답"):
            st.success(st.session_state["feedback"])
        else:
            st.error(st.session_state["feedback"])

        if st.button("다음 문제"):
            go_next()
