import random
import streamlit as st

st.set_page_config(page_title="사칙연산 게임", page_icon="🎯")

st.title("🎯 간단한 사칙연산 게임")
st.write("아래에서 문제 수와 연산을 선택하고 도전해 보세요.")

if "score" not in st.session_state:
    st.session_state.score = 0
    st.session_state.question_index = 0
    st.session_state.total_questions = 5
    st.session_state.question = ""
    st.session_state.answer = None
    st.session_state.feedback = ""
    st.session_state.started = False

operations = st.multiselect("사용할 연산 선택", ["+", "-", "×", "÷"], default=["+", "-", "×"])
total_questions = st.slider("문제 수", 3, 10, value=5)

start_game = st.button("게임 시작")

if start_game or not st.session_state.started:
    if start_game:
        st.session_state.score = 0
        st.session_state.question_index = 0
        st.session_state.total_questions = total_questions
        st.session_state.feedback = ""
        st.session_state.started = True

    if not operations:
        st.warning("적어도 하나의 연산을 선택하세요.")
    else:
        if st.session_state.question_index == 0 and st.session_state.question == "":
            st.session_state.question, st.session_state.answer = None, None
            st.session_state.question_index = 0

        if st.session_state.question_index < st.session_state.total_questions:
            if st.session_state.question is None or st.session_state.question == "":
                op = random.choice(operations)
                a = random.randint(1, 20)
                b = random.randint(1, 20)
                if op == "+":
                    question_text = f"{a} + {b} = ?"
                    correct_answer = a + b
                elif op == "-":
                    if a < b:
                        a, b = b, a
                    question_text = f"{a} - {b} = ?"
                    correct_answer = a - b
                elif op == "×":
                    question_text = f"{a} × {b} = ?"
                    correct_answer = a * b
                else:
                    correct_answer = a
                    dividend = a * b
                    question_text = f"{dividend} ÷ {a} = ?"
                st.session_state.question = question_text
                st.session_state.answer = correct_answer

            st.markdown(f"### 문제 {st.session_state.question_index + 1} / {st.session_state.total_questions}")
            st.markdown(f"**{st.session_state.question}**")
            user_answer = st.number_input("정답 입력", value=0, step=1, format="%d")
            submit = st.button("제출")

            if submit:
                if user_answer == st.session_state.answer:
                    st.session_state.score += 1
                    st.session_state.feedback = "🎉 정답입니다!"
                else:
                    st.session_state.feedback = f"❌ 틀렸습니다. 정답은 {st.session_state.answer}입니다."

                st.session_state.question_index += 1
                st.session_state.question = ""
                st.experimental_rerun()

            if st.session_state.feedback:
                st.info(st.session_state.feedback)

        else:
            st.success(f"게임 종료! {st.session_state.total_questions}문제 중 {st.session_state.score}문제 정답")
            if st.button("다시 하기"):
                st.session_state.started = False
                st.session_state.question = ""
                st.session_state.feedback = ""
                st.experimental_rerun()
