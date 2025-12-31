import streamlit as st
st.title('Perkenalkan Dirimu')
siap = st.button('Mau?')
if siap:
    st.text_input('Halo, siapa namamu? ')
    kirim = st.button('Kirim')
    if kirim:
        st.write('Salam kenal, namaku Kun Zidane')
        st.text_input('Kamu orang mana? ')
        kirims = st.button('Kirim')
        if kirims:
            st.write('Aku dari Purworejo, lahir dan tinggal di sini juga')
            st.text_input('Bagaimana harimu? ')
            kirimk = st.button('Kirim')
            if kirimk:
                st.write('Semoga kita bisa berteman >_<')

