        # Do not silently send a prompt if every selected file failed.
        if uploaded_files and not attachment_parts and not user_prompt.strip():
            st.stop()

    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)
        if uploaded_files:
            st.caption("Fichiers joints : " + ", ".join(f.name for f in uploaded_files))

    with st.chat_message("assistant"):
        with st.spinner("Phronesis.IA réfléchit…"):
            try:
                answer, search_used = generate_answer(
                    client, user_prompt, attachment_parts, search_enabled
                )
                st.markdown(answer)
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )
                if mode == "Normal":
                    st.session_state.normal_count += 1
                else:
                    st.session_state.complex_count += 1
                if search_used:
                    st.session_state.search_count += 1
            except Exception as exc:
                error_text = get_error_message(exc)
                st.error(error_text)
                # Remove the unanswered user turn from the model history.
                if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
                    st.session_state.messages.pop()

    st.rerun()

st.markdown(
    f'<div class="ns-footer">{ui["footer"]}</div>',
    unsafe_allow_html=True,
)
