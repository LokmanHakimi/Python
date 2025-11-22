import streamlit as st 
# title() --> It will display a big title on web page
st.title("My first Streamlit App")
# write() --> it will normal text on web page
st.write("Hello World")
st.write("Learning streamlit is fun")

st.title("😎 Exploring Streamlit Widget")
st.header("Bold and Italic Text")
st.write("this is **BoldText** and this is an *Italic Text*")

st.header("Number Slider")
age=st.slider("Select Your Age",1,100,30) #min max defultvalue
st.write("Youre Age is😁:",age)

st.header("")










# markdown can be used for HTML content
st.markdown("""
<h3>HTML Tag</h3>
<p>This is a paragraph</p>
""",unsafe_allow_html=True)
st.write( "learn More About Streamlit Using : https://streamlit.io/ Link")
st.markdown("""
<p>Learn More About Streamlit Using :  
            <a href="https://streamlit.io/" title="Streamlit Official Docs">Streamlit</a> Link</p>
""",unsafe_allow_html=True)
 
st.header("Streamlit Code")
code1='''
def hello():
    print('I am the function')
'''

st.code(code1,language="python")

#latex() --> used to show ML Formula's
st.latex("(a+b)^2 = a^2+b^2+2ab")
st.latex(r"\frac {1}{1+e^-score}") 
