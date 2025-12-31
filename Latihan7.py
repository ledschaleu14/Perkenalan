import streamlit as st
st.title('Perkenalkan Dirimu')
siap = st.button('Mau?')
if siap:
    st.text_input('Halo, siapa namamu? ')
    kirim = st.button('Kirim')
    if kirim:
        st.text_input('Salam kenal, namaku Kun Zidane. Kamu orang mana? ')
        kirims = st.button('Kirim')
        if kirims:
            st.text_input('Aku dari Purworejo, lahir dan tinggal di sini juga. Bagaimana harimu? ')
            kirimk = st.button('Kirim')
            if kirimk:
                st.write('Semoga kita bisa berteman >_<')


