import streamlit as st

st.set_page_config(page_title="Vize-Final sorunları",page_icon="🎓",layout="centered")




if "sayfa" not in st.session_state:
    st.session_state.sayfa = "ana"

if st.session_state.sayfa == "ana" :
    st.title("Final-Vize Sorunları")
    col1 , col2 = st.columns(2)

    with col1:
        if st.button("Final hesaplama",use_container_width=True):
            st.session_state.sayfa = "final"
            st.rerun()

    with col2:
        if st.button("Dersten geçme",use_container_width=True):
            st.session_state.sayfa = "geçme"
            st.rerun()


#Final sayfası

elif st.session_state.sayfa == "final":
    st.title("Final notu hesaplama")

    geçme = st.number_input("Geçme notu",value=50.0,max_value=100.0,min_value=0.0)
    vize = st.number_input("Vize notun",max_value=100.0,min_value=0.0)
    vize_oranı = st.slider("vizenin ortalamaya oranı",min_value=5.0,max_value=95.0,value=40.0,step=5.0)
    final_limit = st.slider("Üniversitenizin minimum final baraj notu",min_value=0,max_value=100,value=50,step=1)
    final_oranı = 100 - vize_oranı


    if st.button("Hesapla"):
        gereken = ((geçme*100)-(vize*vize_oranı))/final_oranı


        if gereken > 100:
            st.error(f"Finalden 100 alsanız bile bu vize notuyla dersi geçemezsiniz.")
        elif gereken <= final_limit:
            st.success(f"Ortalamanız yeterli!- Final barajını ({final_limit}) geçmeniz yeterli. (Gereken : {final_limit:.2f})")
        else:
            st.success(f"Alman gereken final notu: {gereken:.2f} - Final notu sınırı: {final_limit}")
        

    st.divider()

    if st.button("Geri"):
        st.session_state.sayfa = "ana"
        st.rerun()


#Geçme sayfası

elif st.session_state.sayfa == "geçme":
    st.title("Dersten geçmeyi test etme")
    geçme = st.number_input("Geçme notu:",value=50.0,max_value=100.0,min_value=0.0)
    vize = st.number_input("Vize notu:",max_value=100.0,min_value=0.0)
    final = st.number_input("Final notu:",max_value=100.0,min_value=0.0)
    vize_oranı = st.slider("vizenin ortalamaya oranı: ",min_value=5.0,max_value=95.0,value=40.0,step=5.0)
    final_limit = st.slider("Üniversitenin baraj final notu: ",min_value=0,max_value=100,value=50,step=1)
    final_oranı = 100 - vize_oranı

    ortalama = ((vize*vize_oranı)+(final*final_oranı))/100


    if final < final_limit or 0<= ortalama <50:
        harf ="FF"

    elif 90 <= ortalama <= 100 :
        harf = "AA"

    elif 85 <= ortalama <90:
        harf = "BA"

    elif 80<= ortalama < 85:
        harf = "BB"

    elif 75 <= ortalama < 80:
        harf = "CB"

    elif 70 <= ortalama < 75:
        harf = "CC"

    elif 65 <= ortalama < 70:
        harf ="DC"

    elif 60 <= ortalama < 65:
        harf ="DD"

    elif 50 <= ortalama < 60:
        harf = "FD"




    if st.button("Hesapla"):

        if ortalama >= geçme and final >= final_limit:
            st.success(f"Dersten Geçtiniz. - Ortalama: {ortalama:.2f} - Harf notunuz: {harf}")
        else:
            st.error(f"Dersten Kaldınız. - Ortalama: {ortalama:.2f} - Harf notunuz: {harf}")

    st.divider()
    if st.button("Geri"):
        st.session_state.sayfa = "ana"
        st.rerun()
