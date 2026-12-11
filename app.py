import streamlit as st
import requests
import os
from pathlib import Path
st.set_page_config(page_title='Gym Membership AI | Anish CodeLab', page_icon='💪', layout='wide')
ROOT=Path(__file__).parent
st.markdown('''<style>.stApp{background:#101713;color:#f0f5f0} [data-testid="stForm"]{border:1px solid #365443;border-radius:18px;padding:24px} .hero{padding:24px 0} .hero h1{font-size:3rem;color:#a5ef81} .stButton button,.stFormSubmitButton button{border-radius:12px;font-weight:700}</style>''',unsafe_allow_html=True)
st.sidebar.image(str(ROOT/'images/logo.png'),width=160)
st.sidebar.title('Gym Membership AI')
st.sidebar.caption('Powered by Anish CodeLab')
page=st.sidebar.radio('Explore',['Home','Fitness assessment','About'])
if page=='Home':
    st.image(str(ROOT/'images/gym_banner.png'),use_container_width=True)
    st.title('Train smarter. Live stronger.')
    st.write('Discover personalized fitness and nutrition guidance built around your goals.')
    a,b,c=st.columns(3)
    a.subheader('Fitness profile');a.write('Understand your starting point.')
    b.subheader('Nutrition');b.write('Explore balanced food choices.')
    c.subheader('AI guidance');c.write('Get tailored wellness suggestions.')
    st.info('Choose Fitness assessment in the sidebar to get started.')
elif page=='About':
    st.title('About Gym Membership AI')
    st.write('A personalized wellness experience by Anish CodeLab. Guidance is educational, not a medical diagnosis or a substitute for professional care.')
else:
    st.title('Your fitness assessment')
    with st.form('profile'):
        a,b,c=st.columns(3)
        age=a.number_input('Age (years)',min_value=13,max_value=100,value=25)
        height=b.number_input('Height (cm)',min_value=80.0,max_value=250.0,value=170.0)
        weight=c.number_input('Weight (kg)',min_value=20.0,max_value=350.0,value=65.0)
        activity=st.selectbox('Activity level',['Low','Moderate','High'])
        goal=st.selectbox('Goal',['General fitness','Build strength','Improve endurance','Weight management'])
        food=st.selectbox('Food preference',['Vegetarian','Non-vegetarian','Vegan','No preference'])
        consent=st.checkbox('I agree to send these profile details to the fitness service for this assessment.')
        submitted=st.form_submit_button('Generate my fitness guidance',type='primary')
    if submitted:
        st.image(str(ROOT/'images/nutrition.png'),use_container_width=True)
        if age<18:
            st.info('For teens, growth and development matter more than adult BMI or calorie targets. Focus on enjoyable movement, regular balanced meals, hydration and adequate sleep. A parent or healthcare professional can help with individual guidance.')
        else:
            st.metric('BMI (adult screening estimate)',f'{weight/(height/100)**2:.1f}')
            st.caption('BMI is a screening measure, not a diagnosis or a measure of body composition.')
            if not consent:
                st.warning('Consent is required before sending your profile.')
            else:
                try: url=st.secrets.get('GYM_WEBHOOK_URL','')
                except Exception: url=''
                url=url or os.getenv('GYM_WEBHOOK_URL','')
                if not url.startswith('https://'):
                    st.warning('Fitness service is not configured. Please contact the administrator.')
                else:
                    payload=dict(age=age,height=height,weight=weight,activity=activity,goal=goal,food_preference=food,message=f'Adult age {age}, height {height} cm, weight {weight} kg, activity {activity}, goal {goal}, food preference {food}. Provide balanced fitness and nutrition guidance without extreme calorie restriction.')
                    try:
                        with st.spinner('Preparing your guidance...'):
                            r=requests.post(url,json=payload,timeout=60);r.raise_for_status()
                        try: result=r.json()
                        except ValueError: result=r.text
                        if isinstance(result,list) and result: result=result[0]
                        if isinstance(result,dict): result=next((result[k] for k in ('output','response','text','message','answer') if k in result),result)
                        st.subheader('Your personalized guidance')
                        st.write(result)
                    except requests.RequestException:
                        st.error('The fitness service is temporarily unavailable. Please try again later.')
st.divider();st.caption('© Anish CodeLab • Learn • Build • Innovate')
